(() => {
  "use strict";

  const EN = document.documentElement.lang === "en";
  const T = (es, en) => (EN ? en : es);

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  const el = (tag, attrs = {}, ...children) => {
    const node = document.createElement(tag);
    Object.entries(attrs).forEach(([k, v]) => {
      if (v === null || v === undefined || v === false) return;
      if (k === "class") node.className = v;
      else if (k === "text") node.textContent = v;
      else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
      else node.setAttribute(k, v === true ? "" : v);
    });
    children.flat().forEach((c) => c !== null && c !== undefined && node.append(c.nodeType ? c : document.createTextNode(c)));
    return node;
  };
  const icon = (name) => el("i", { class: `fa-solid ${name}`, "aria-hidden": "true" });

  const store = {
    get(key) { try { return JSON.parse(localStorage.getItem(key)); } catch { return null; } },
    set(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch {} },
    remove(key) { try { localStorage.removeItem(key); } catch {} },
  };

  const readJSON = (root, sel) => {
    const node = $(sel, root);
    try { return node ? JSON.parse(node.textContent) : null; } catch { return null; }
  };

  const postJSON = async (url, body) => {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      credentials: "same-origin",
      body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    return res.json();
  };

  $$(".navbar-burger").forEach((burger) => {
    burger.addEventListener("click", () => {
      const target = document.getElementById(burger.dataset.target);
      const open = burger.classList.toggle("is-active");
      target?.classList.toggle("is-active", open);
      burger.setAttribute("aria-expanded", String(open));
    });
  });
  $$("#nf-menu a").forEach((a) => a.addEventListener("click", () => {
    $(".navbar-burger")?.classList.remove("is-active");
    $("#nf-menu")?.classList.remove("is-active");
  }));

  $$(".notification .delete").forEach((btn) => btn.addEventListener("click", () => btn.parentElement.remove()));
  setTimeout(() => $$(".glass-notification").forEach((n) => n.remove()), 7000);

  let lastFocus = null;
  const openModal = (modal) => {
    if (!modal) return;
    lastFocus = document.activeElement;
    modal.classList.add("is-active");
    modal.setAttribute("aria-hidden", "false");
    document.documentElement.classList.add("is-clipped");
    ($("[data-modal-close].button, button.button", modal) || $("[data-modal-close]", modal))?.focus();
  };
  const closeModal = (modal) => {
    if (!modal) return;
    modal.classList.remove("is-active");
    modal.setAttribute("aria-hidden", "true");
    document.documentElement.classList.remove("is-clipped");
    lastFocus?.focus?.();
  };
  document.addEventListener("click", (e) => {
    const opener = e.target.closest("[data-modal-target]");
    if (opener) { openModal(document.getElementById(opener.dataset.modalTarget)); return; }
    const closer = e.target.closest("[data-modal-close]");
    if (closer) closeModal(closer.closest(".modal"));
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") $$(".modal.is-active").forEach(closeModal);
  });

  const confirmModal = $("#confirm-modal");
  let pendingForm = null;
  $$("form[data-confirm]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      if (form.dataset.confirmed === "1" || !confirmModal) return;
      e.preventDefault();
      pendingForm = form;
      $("[data-confirm-text]", confirmModal).textContent = form.dataset.confirm || T("Esta acción no se puede deshacer.", "This action cannot be undone.");
      openModal(confirmModal);
    });
  });
  $("[data-confirm-accept]")?.addEventListener("click", () => {
    if (!pendingForm) return;
    pendingForm.dataset.confirmed = "1";
    closeModal(confirmModal);
    pendingForm.submit();
  });

  $$("[data-tabs]").forEach((wrap) => {
    const tabs = $$("[data-tab]", wrap);
    tabs.forEach((tab) => tab.addEventListener("click", () => {
      tabs.forEach((t) => {
        const active = t === tab;
        t.parentElement.classList.toggle("is-active", active);
        t.setAttribute("aria-selected", String(active));
        const panel = document.getElementById(t.dataset.tab);
        if (panel) panel.hidden = !active;
      });
    }));
  });

  $$("[data-counter]").forEach((field) => {
    const max = field.getAttribute("maxlength");
    if (!max) return;
    const counter = el("p", { class: "char-counter" });
    field.closest(".control, .field")?.append(counter);
    const update = () => { counter.textContent = `${field.value.length}/${max}`; };
    field.addEventListener("input", update);
    update();
  });

  $$("[data-file]").forEach((wrap) => {
    const input = $("input[type=file]", wrap);
    const name = $("[data-file-name]", wrap);
    input?.addEventListener("change", () => { if (input.files.length) name.textContent = input.files[0].name; });
  });

  $$("[data-print]").forEach((btn) => btn.addEventListener("click", () => window.print()));
  $$("[data-today]").forEach((node) => {
    node.textContent = new Date().toLocaleDateString(EN ? "en" : "es", { day: "numeric", month: "long", year: "numeric" });
  });

  $$("[data-checklist]").forEach((form) => {
    const result = $("[data-checklist-result]", form);
    const count = $("[data-checklist-count]", form);
    const message = $("[data-checklist-message]", form);
    const mascot = $("[data-checklist-mascot]", form);
    const update = () => {
      const checked = $$("input[type=checkbox]:checked", form);
      const acute = checked.filter((i) => i.dataset.kind === "aguda").length;
      const chronic = checked.length - acute;
      let level = "none";
      let text = T("Marca las casillas que apliquen a ti.", "Check the boxes that apply to you.");
      if (checked.length >= 4 || acute >= 3) {
        level = "alert";
        text = T("Te recomendamos acudir con tu médico pronto.", "We recommend seeing your doctor soon.");
      } else if (checked.length > 0) {
        level = "watch";
        text = T("Vigila cómo te sientes y coméntalo en tu próxima consulta.", "Keep an eye on how you feel and mention it at your next appointment.");
      }
      count.textContent = T(`Marcaste ${acute} ${acute === 1 ? "agudo" : "agudos"} y ${chronic} ${chronic === 1 ? "crónico" : "crónicos"}.`,
        `You checked ${acute} acute and ${chronic} chronic.`);
      message.textContent = text;
      result.dataset.level = level;
      if (mascot) mascot.src = mascot.dataset[`mascot${level[0].toUpperCase()}${level.slice(1)}`] || mascot.src;
    };
    form.addEventListener("change", update);
    form.addEventListener("reset", () => setTimeout(update));
  });

  $$("[data-decision-tree]").forEach((root) => {
    const tree = readJSON(root, "[data-tree]");
    if (!tree) return;
    const nodeBox = $("[data-tree-node]", root);
    const pathBox = $("[data-tree-path]", root);
    const backBtn = $("[data-tree-back]", root);
    const mascot = $("[data-tree-mascot]", root);
    let history = [{ id: "start", label: null }];

    const render = () => {
      const current = history[history.length - 1];
      const node = tree[current.id];
      nodeBox.replaceChildren();
      pathBox.replaceChildren(...history.filter((h) => h.label).map((h) => el("li", { text: h.label })));
      backBtn.hidden = history.length <= 1;

      if (node.result) {
        const r = node.result;
        mascot.src = root.dataset[`mascot${r.tone[0].toUpperCase()}${r.tone.slice(1)}`] || mascot.src;
        const box = el("div", { class: `tree-result tone-${r.tone}` },
          el("h3", { text: r.title }),
          el("p", { text: r.text }),
        );
        if (r.cta) {
          box.append(el("a", { class: "button is-medical is-rounded is-small mt-3", href: r.cta.href },
            el("span", { text: r.cta.label }), el("span", { class: "icon" }, icon("fa-arrow-right"))));
        }
        nodeBox.append(box);
      } else {
        mascot.src = root.dataset.mascotQuestion || mascot.src;
        nodeBox.append(
          el("p", { class: "tree-question", text: node.question }),
          el("div", { class: "tree-options" }, node.options.map((opt) =>
            el("button", {
              type: "button",
              class: "tree-option",
              onclick: () => { history.push({ id: opt.next, label: opt.label }); render(); },
            }, icon(opt.icon || "fa-circle"), el("span", { text: opt.label })),
          )),
        );
      }
    };
    backBtn.addEventListener("click", () => { history.pop(); render(); });
    render();
  });

  $$("[data-kidney]").forEach((root) => {
    const parts = readJSON(root, "[data-kidney-parts]") || {};
    const figure = $("[data-kidney-figure]", root);
    const title = $("[data-kidney-title]", root);
    const simple = $("[data-kidney-simple]", root);
    const detail = $("[data-kidney-detail]", root);
    const eyebrow = $("[data-kidney-eyebrow]", root);

    const select = (part) => {
      const info = parts[part.dataset.part];
      if (!info) return;
      $$(".k-part", root).forEach((p) => p.classList.toggle("is-active", p === part));
      eyebrow.textContent = T("Parte seleccionada", "Selected part");
      title.textContent = info.title;
      simple.textContent = info.simple;
      detail.textContent = info.detail;
      detail.hidden = false;
    };
    $$(".k-part", root).forEach((part) => {
      part.addEventListener("click", () => select(part));
      part.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(part); } });
    });
    $$("[data-kidney-state]", root).forEach((btn) => btn.addEventListener("click", () => {
      const state = btn.dataset.kidneyState;
      figure.className = figure.className.replace(/state-\w+/, `state-${state}`);
      $$("[data-kidney-state]", root).forEach((b) => {
        b.classList.toggle("is-selected", b === btn);
        b.setAttribute("aria-pressed", String(b === btn));
      });
      $$("[data-state-text]", root).forEach((t) => { t.hidden = t.dataset.stateText !== state; });
    }));
  });

  const renderOptions = (container, options, onPick) => {
    container.replaceChildren(...options.map(([letter, text]) =>
      el("button", {
        type: "button",
        class: "option-btn",
        role: "radio",
        "aria-checked": "false",
        "data-letter": letter,
        onclick: (e) => {
          $$(".option-btn", container).forEach((b) => {
            const on = b === e.currentTarget;
            b.classList.toggle("is-selected", on);
            b.setAttribute("aria-checked", String(on));
          });
          onPick(letter);
        },
      }, el("span", { class: "opt-letter", text: letter }), el("span", { text })),
    ));
  };

  const scoreMascot = (root, pct) =>
    pct >= 70 ? root.dataset.mascotHigh : pct >= 40 ? root.dataset.mascotMid : root.dataset.mascotLow;

  const showResult = (root, data, extraDetail) => {
    const mascot = $("[data-result-mascot]", root);
    mascot.src = scoreMascot(root, data.score_pct);
    mascot.alt = T("Prof. Renito reaccionando a tu resultado", "Prof. Renito reacting to your result");
    $("[data-result-score]", root).textContent = data.score_pct;
    $("[data-result-message]", root).textContent = data.message;
    $("[data-result-detail]", root).textContent = extraDetail || T(`${data.correct} de ${data.total} respuestas correctas.`, `${data.correct} of ${data.total} correct answers.`);
  };

  $$("[data-case-sim]").forEach((root) => {
    const stages = readJSON(root, "[data-stages]") || [];
    const intro = $("[data-sim-intro]", root);
    const stageBox = $("[data-sim-stage]", root);
    const resultBox = $("[data-sim-result]", root);
    const nextBtn = $("[data-sim-next]", root);
    const errorBox = $("[data-sim-error]", root);
    const answers = {};
    let index = 0;

    const showStage = () => {
      const stage = stages[index];
      $("[data-sim-step]", root).textContent = T(`Etapa ${index + 1} de ${stages.length}`, `Stage ${index + 1} of ${stages.length}`);
      $("[data-sim-type]", root).textContent = stage.stage_label;
      $("[data-sim-narrative]", root).textContent = stage.narrative;
      $("[data-sim-question]", root).textContent = stage.question;
      nextBtn.disabled = true;
      $("span", nextBtn).textContent = index === stages.length - 1 ? T("Finalizar caso", "Finish case") : T("Continuar", "Continue");
      renderOptions($("[data-sim-options]", root), stage.options, (letter) => {
        answers[stage.id] = letter;
        nextBtn.disabled = false;
      });
      stageBox.scrollIntoView({ behavior: "smooth", block: "start" });
    };

    const finish = async () => {
      nextBtn.classList.add("is-loading");
      errorBox.hidden = true;
      try {
        const data = await postJSON(`/api/clinical-cases/${root.dataset.caseId}/evaluate`, { answers });
        const list = $("[data-result-list]", root);
        list.replaceChildren(...data.results.map((r) => el("li", { class: `feedback-item ${r.is_correct ? "" : "is-wrong"}` },
          el("p", {}, el("span", { class: `fb-tag ${r.is_correct ? "ok" : "bad"}` },
            icon(r.is_correct ? "fa-circle-check" : "fa-circle-xmark"), ` ${r.is_correct ? T("Correcto", "Correct") : T("Requiere más estudio", "Needs more study")}`)),
          el("strong", { text: r.label }),
          el("p", { class: "is-size-7 muted", text: T(`Tu respuesta: ${r.selected ?? "—"} · Esperada: ${r.correct_option}`, `Your answer: ${r.selected ?? "—"} · Expected: ${r.correct_option}`) }),
          el("p", { text: r.explanation }),
        )));
        showResult(root, data);
        stageBox.hidden = true;
        resultBox.hidden = false;
        resultBox.scrollIntoView({ behavior: "smooth", block: "start" });
      } catch {
        errorBox.textContent = T("No pudimos evaluar el caso. Revisa tu conexión e inténtalo de nuevo.", "We couldn't evaluate the case. Check your connection and try again.");
        errorBox.hidden = false;
      } finally {
        nextBtn.classList.remove("is-loading");
      }
    };

    $("[data-sim-start]", root)?.addEventListener("click", () => {
      intro.hidden = true;
      stageBox.hidden = false;
      showStage();
    });
    nextBtn.addEventListener("click", () => {
      if (index < stages.length - 1) { index += 1; showStage(); } else { finish(); }
    });
  });

  $$("[data-quiz]").forEach((root) => {
    const questions = readJSON(root, "[data-questions]") || [];
    if (!questions.length) return;
    const mode = root.dataset.mode;
    const setKey = `nefro.quiz.${root.dataset.set}`;
    const pairKey = root.dataset.pair ? `nefro.quiz.${root.dataset.pair}` : null;
    const body = $("[data-quiz-body]", root);
    const resultBox = $("[data-quiz-result]", root);
    const doneBox = $("[data-quiz-done]", root);
    const nextBtn = $("[data-quiz-next]", root);
    const checkBtn = $("[data-quiz-check]", root);
    const feedback = $("[data-quiz-feedback]", root);
    const errorBox = $("[data-quiz-error]", root);
    const liveScore = $("[data-quiz-score-live]", root);
    const withFeedback = mode !== "pretest";
    const answers = {};
    let index = 0;
    let correctCount = 0;
    let selected = null;

    const previous = store.get(setKey);
    if (mode === "pretest" && previous) {
      doneBox.hidden = false;
      body.hidden = true;
      $("[data-quiz-prev]", root).textContent = `${previous.score_pct}% (${previous.correct}/${previous.total})`;
    }
    $("[data-quiz-reset]", root)?.addEventListener("click", () => { store.remove(setKey); window.location.reload(); });

    const showQuestion = () => {
      const q = questions[index];
      selected = null;
      feedback.hidden = true;
      $("[data-quiz-step]", root).textContent = T(`Pregunta ${index + 1} de ${questions.length}`, `Question ${index + 1} of ${questions.length}`);
      $("[data-quiz-statement]", root).textContent = q.statement;
      nextBtn.disabled = true;
      nextBtn.hidden = withFeedback;
      checkBtn.hidden = !withFeedback;
      checkBtn.disabled = true;
      $("span", nextBtn).textContent = index === questions.length - 1 ? T("Ver resultado", "View result") : T("Siguiente", "Next");
      renderOptions($("[data-quiz-options]", root), q.options, (letter) => {
        selected = letter;
        answers[q.id] = letter;
        if (withFeedback) checkBtn.disabled = false; else nextBtn.disabled = false;
      });
    };

    checkBtn.addEventListener("click", async () => {
      const q = questions[index];
      checkBtn.classList.add("is-loading");
      errorBox.hidden = true;
      try {
        const data = await postJSON("/api/question-bank/evaluate", { answers: { [q.id]: selected } });
        const r = data.results[0];
        if (r.is_correct) correctCount += 1;
        $$(".option-btn", root).forEach((b) => {
          b.disabled = true;
          if (b.dataset.letter === r.correct_option) b.classList.add("is-correct");
          else if (b.dataset.letter === selected) b.classList.add("is-wrong");
        });
        feedback.className = `quiz-feedback ${r.is_correct ? "is-ok" : "is-bad"}`;
        feedback.replaceChildren(
          el("p", { class: "has-text-weight-bold" }, icon(r.is_correct ? "fa-circle-check" : "fa-circle-xmark"),
            r.is_correct ? T(" ¡Correcto!", " Correct!") : T(` Respuesta correcta: ${r.correct_option}`, ` Correct answer: ${r.correct_option}`)),
          el("p", { text: r.explanation }),
        );
        feedback.hidden = false;
        liveScore.hidden = false;
        liveScore.textContent = T(`${correctCount} correctas`, `${correctCount} correct`);
        checkBtn.hidden = true;
        nextBtn.hidden = false;
        nextBtn.disabled = false;
      } catch {
        errorBox.textContent = T("No pudimos comprobar tu respuesta. Inténtalo de nuevo.", "We couldn't check your answer. Please try again.");
        errorBox.hidden = false;
      } finally {
        checkBtn.classList.remove("is-loading");
      }
    });

    const finish = async () => {
      let data;
      if (withFeedback) {
        const pct = Math.round((correctCount * 100) / questions.length);
        data = { total: questions.length, correct: correctCount, score_pct: pct };
        data.message = pct >= 80 ? T("¡Excelente! Dominas este tema.", "Excellent! You've mastered this topic.") : pct >= 60 ? T("Buen trabajo. Repasa las explicaciones para afianzar.", "Good job. Review the explanations to reinforce it.")
          : pct >= 40 ? T("Vas en camino: revisa la información de alto rendimiento.", "You're on your way: review the high-yield information.") : T("Este tema requiere más estudio. ¡Tú puedes!", "This topic needs more study. You can do it!");
      } else {
        nextBtn.classList.add("is-loading");
        try {
          data = await postJSON("/api/question-bank/evaluate?reveal=false", { answers });
        } catch {
          errorBox.textContent = T("No pudimos calcular tu resultado. Inténtalo de nuevo.", "We couldn't calculate your result. Please try again.");
          errorBox.hidden = false;
          nextBtn.classList.remove("is-loading");
          return;
        }
      }
      store.set(setKey, { score_pct: data.score_pct, correct: data.correct, total: data.total, date: Date.now() });
      showResult(root, data, mode === "pretest"
        ? T(`${data.correct} de ${data.total} correctas. Las respuestas se revelan en el postest.`, `${data.correct} of ${data.total} correct. Answers are revealed in the posttest.`)
        : undefined);

      if (mode === "postest" && pairKey) {
        const pre = store.get(pairKey);
        const compare = $("[data-compare]", root);
        compare.hidden = false;
        $("[data-compare-post]", root).textContent = `${data.score_pct}%`;
        if (pre) {
          const diff = data.score_pct - pre.score_pct;
          $("[data-compare-pre]", root).textContent = `${pre.score_pct}%`;
          $("[data-compare-text]", root).textContent = diff > 0 ? T(`¡Mejoraste ${diff} puntos respecto a tu pretest!`, `You improved by ${diff} points compared to your pretest!`)
            : diff === 0 ? T("Mantuviste tu resultado. Repasa las explicaciones para seguir avanzando.", "You kept the same result. Review the explanations to keep improving.")
            : T(`Bajaste ${Math.abs(diff)} puntos. Revisa la información de alto rendimiento y vuelve a intentarlo.`, `You dropped ${Math.abs(diff)} points. Review the high-yield information and try again.`);
        } else {
          $("[data-compare-pre]", root).textContent = "—";
          $("[data-compare-text]", root).textContent = T("Haz el pretest correspondiente para comparar tu avance.", "Take the matching pretest to compare your progress.");
        }
      }
      body.hidden = true;
      resultBox.hidden = false;
      resultBox.scrollIntoView({ behavior: "smooth", block: "start" });
    };

    nextBtn.addEventListener("click", () => {
      if (index < questions.length - 1) { index += 1; showQuestion(); } else { finish(); }
    });
    showQuestion();
  });
})();
