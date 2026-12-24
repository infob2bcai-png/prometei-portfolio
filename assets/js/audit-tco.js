(() => {
  "use strict";
  const months = 12;
  const demo = {
    volume: 1000, rate: 700, minutes: 8, monthly: 10000,
    integration: { minutes: 3, monthly: 15000, setup: 90000, realized: 50 },
    replacement: { minutes: 2, monthly: 13000, setup: 220000, realized: 60 },
  };

  function forecast(input) {
    const currentHours = input.minutes * input.volume / 60;
    const currentPayroll = currentHours * input.rate;
    const currentMonthly = currentPayroll + input.monthly;
    const baseline = { unit: currentMonthly / input.volume, annual: currentMonthly * months };
    function compare(scenario) {
      const hours = currentHours - scenario.minutes * input.volume / 60;
      // Use full labor capacity for unit cost and realizable reductions for the cash flow.
      const payrollDelta = (hours > 0 ? hours * scenario.realized / 100 : hours) * input.rate;
      const monthlySaving = payrollDelta + input.monthly - scenario.monthly;
      const annual = (currentMonthly - monthlySaving) * months + scenario.setup;
      return {
        unit: scenario.minutes * input.rate / 60 + scenario.monthly / input.volume,
        annual, hours, monthlySaving,
        effect: baseline.annual - annual,
        payback: monthlySaving >= 0.005 ? scenario.setup / monthlySaving : null,
      };
    }
    return { baseline, integration: compare(input.integration), replacement: compare(input.replacement) };
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { forecast, demo };
    return;
  }

  const number = new Intl.NumberFormat("ru", { maximumFractionDigits: 2 });
  const whole = new Intl.NumberFormat("ru", { maximumFractionDigits: 0 });
  const rubles = (value) => whole.format(value) + " ₽";
  const operation = (value) => number.format(value) + " ₽";
  const hoursText = (value) => value < 0 ? "Ещё " + number.format(-value) + " ч/мес." : number.format(value) + " ч/мес.";
  const paybackText = (value) => value === null ? "Не окупается" : value === 0 ? "Сразу" : number.format(value) + " мес.";
  const signedMoney = (value) => (Math.round(value) > 0 ? "+" : "") + rubles(value);
  const fields = {
    volume: ["Операций в месяц", 1, 10000000, 1],
    rate: ["Стоимость часа работы, ₽", 0, 1000000, 0.01],
    minutes: ["Минут на одну операцию", 0, 10000, 0.01],
    monthly: ["Прочие расходы в месяц, ₽", 0, 1000000000, 0.01],
    setup: ["Разовые расходы, ₽", 0, 1000000000, 0.01],
    realized: ["Высвобождённое время, дающее денежную экономию, %", 0, 100, 1],
  };
  const sharedMetrics = [
    ["unit", "Стоимость операции", operation],
    ["annual", "Затраты за 12 месяцев", rubles],
  ];
  const scenarioMetrics = [...sharedMetrics,
    ["payback", "Окупаемость", paybackText],
    ["effect", "Разница за первый год", signedMoney],
    ["hours", "Высвобождённое время", hoursText],
  ];
  const scenarios = [
    ["integration", "Интеграция", "Сохраняем систему и добавляем ИИ."],
    ["replacement", "Замена", "Переходим на другое решение."],
  ];

  function inputs(scope, title, values) {
    return '<fieldset class="tco-fieldset"><legend>' + title + '</legend>' + Object.entries(values).map(([key, value]) => {
      const [label, min, max, step] = fields[key];
      return '<label>' + label + '<input type="number" inputmode="' + (step === 1 ? "numeric" : "decimal") +
        '" required min="' + min + '" max="' + max + '" step="' + step + '" name="' + scope + key + '" value="' + value + '"></label>';
    }).join("") + '</fieldset>';
  }

  function resultCard(key, title, detail, metrics) {
    const rows = metrics.map(([field, label]) => '<div' + (field === "hours" ? ' class="tco-hours"' : '') +
      '><dt>' + label + '</dt><dd data-tco-value="' + key + '-' + field + '">—</dd></div>').join("");
    return '<article class="tco-card"><h3>' + title + '</h3><p>' + detail + '</p><dl>' + rows + '</dl></article>';
  }

  function readForm(form) {
    const values = (scope, schema) => Object.fromEntries(
      Object.keys(schema).map(key => [key, form.elements.namedItem(scope + key).valueAsNumber])
    );
    return {
      ...values("", { volume: 0, rate: 0, minutes: 0, monthly: 0 }),
      integration: values("integration-", demo.integration),
      replacement: values("replacement-", demo.replacement),
    };
  }

  function briefText(input, model, research) {
    const lines = [
      "Прометей · предварительный расчёт внедрения ИИ",
      "Равномерная нагрузка в течение 12 месяцев. Суммы в рублях.",
      ...(research || []),
      "Операций в месяц — " + whole.format(input.volume),
      "Стоимость часа — " + operation(input.rate),
      "Сейчас — " + number.format(input.minutes) + " мин/операция, прочие расходы " + operation(input.monthly) + " в месяц",
      ...sharedMetrics.map(([key, label, format]) => label + " сейчас — " + format(model.baseline[key])),
    ];
    for (const [key, title] of scenarios) {
      const scenario = input[key];
      lines.push("", title, "Минут на операцию — " + number.format(scenario.minutes),
        "Прочие расходы в месяц — " + operation(scenario.monthly),
        "Разовые расходы — " + operation(scenario.setup),
        "Доля времени с денежной экономией — " + scenario.realized + "%",
        ...scenarioMetrics.map(([metric, label, format]) => label + " — " + format(model[key][metric])));
    }
    return lines.join("\n");
  }

  function showValues(host, model, lists) {
    for (const [key, metrics] of lists) {
      for (const [field, , format] of metrics) {
        host.querySelector('[data-tco-value="' + key + '-' + field + '"]').textContent = model ? format(model[key][field]) : "—";
      }
    }
  }

  function mountFull(host) {
    const { volume, rate, minutes, monthly } = demo;
    host.innerHTML = '<div class="tco-results">' +
      resultCard("baseline", "Сейчас", "Текущий способ работы", sharedMetrics) +
      scenarios.map(([key, title, detail]) => resultCard(key, title, detail, scenarioMetrics)).join("") +
      '</div><p class="tco-note">Плюс за первый год означает экономию, минус — рост расходов. ' +
      'Стоимость операции включает работу и регулярные расходы. Затраты за 12 месяцев учитывают и запуск.</p>' +
      '<details class="tco-details"><summary>Изменить исходные данные</summary>' +
      '<form class="tco-form"><p class="tco-note">В полях пример. Расчёт предполагает одинаковый объём все 12 месяцев. ' +
      'В прочие расходы включайте действующие и новые лицензии, ИИ и поддержку, которые нужны в этом сценарии.</p>' +
      '<div class="tco-fields">' + inputs("", "Сейчас", { volume, rate, minutes, monthly }) +
      inputs("integration-", "Интеграция", demo.integration) +
      inputs("replacement-", "Замена", demo.replacement) +
      '</div><p class="tco-note">Если зарплатные расходы сохранятся, укажите 0%. Время при этом всё равно отобразится отдельно. ' +
      'Разовые расходы могут включать перенос данных и обучение.</p>' +
      '<button class="tco-action tco-primary" type="submit">Рассчитать</button></form></details>' +
      '<div class="tco-actions"><button class="tco-action" type="button" data-copy>Скопировать расчёт</button></div>' +
      '<p class="tco-note" role="status" data-tco-status></p>';
    const form = host.querySelector("form");
    const status = host.querySelector("[data-tco-status]");
    const lists = [["baseline", sharedMetrics], ...scenarios.map(([key]) => [key, scenarioMetrics])];
    const copy = host.querySelector("[data-copy]");
    function update(message = "") {
      const valid = form.matches(":valid");
      const input = valid ? readForm(form) : null;
      const model = input ? forecast(input) : null;
      showValues(host, model, lists);
      copy.disabled = !model;
      status.textContent = model ? message : "Заполните все поля, чтобы обновить расчёт.";
      return { input, model };
    }
    form.addEventListener("input", () => update());
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      update("Расчёт обновлён.");
    });
    copy.addEventListener("click", async () => {
      const { input, model } = update();
      if (!model) return;
      const research = host.parentElement.querySelector("[data-tco-research]");
      const reference = research && !research.hidden ? [research.textContent, research.dataset.source].filter(Boolean) : [];
      const text = briefText(input, model, reference);
      try {
        await navigator.clipboard.writeText(text);
        status.textContent = "Расчёт скопирован.";
      } catch {
        const download = document.createElement("a");
        download.href = URL.createObjectURL(new Blob([text + "\n"], { type: "text/plain;charset=utf-8" }));
        download.download = "prometei-audit.txt";
        download.click();
        setTimeout(() => URL.revokeObjectURL(download.href), 1000);
        status.textContent = "Расчёт подготовлен для скачивания.";
      }
    });
    update();
  }

  function mountPreview(host) {
    const volume = host.querySelector("select");
    const value = (key) => host.querySelector('[data-preview="' + key + '"]');
    function update() {
      const model = forecast({ ...demo, volume: Number(volume.value) });
      for (const key of ["baseline", "integration", "replacement"]) value(key).textContent = operation(model[key].unit);
    }
    volume.addEventListener("change", update);
    update();
  }

  document.querySelectorAll("[data-tco-full]").forEach(mountFull);
  document.querySelectorAll("[data-tco-preview]").forEach(mountPreview);
})();
