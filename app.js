(() => {
  const KB = window.ARAMLASTAN_KB || { topics: [], exams: { items: [], topic_ranking: [], summary: {} } };
  const STORAGE_KEY = "aramlastan_mastery_v1";
  const THEME_KEY = "aramlastan_theme_v1";

  let state = {
    view: "dashboard",
    selectedTopicId: KB.topics[0]?.id ?? 1,
    topicFilter: "all",
    topicQuery: "",
    topicRoadmapOrdered: false,
    mastery: loadJson(STORAGE_KEY, {}),
    srData: loadJson("aramlastan_sr_v1", {}),
    pomodoro: loadJson("aramlastan_pomodoro_v1", { count: 0, streak: 0, lastDate: "", seconds: 1500, mode: "study", studyMins: 25, breakMins: 5 }),
    fcCards: [],
    fcIndex: 0,
    quiz: null,
  };

  function loadJson(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  }

  function saveMastery() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state.mastery));
    } catch {}
  }

  function getStatus(id) {
    return state.mastery[String(id)] || "unseen";
  }

  function setStatus(id, status) {
    if (status === "unseen") delete state.mastery[String(id)];
    else state.mastery[String(id)] = status;
    saveMastery();
    updateProgressUI();
    renderTopicsList();
    renderTopicDetail();
  }

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderMath(el) {
    if (!el || typeof window.renderMathInElement !== "function") return;
    try {
      window.renderMathInElement(el, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false },
          { left: "\\(", right: "\\)", display: false },
          { left: "\\[", right: "\\]", display: true },
        ],
        throwOnError: false,
      });
    } catch {}
  }

  function latexBlock(latex) {
    if (!latex) return "";
    return `$$${latex}$$`;
  }

  // Theme
  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    const icon = document.getElementById("themeIcon");
    const label = document.getElementById("themeLabel");
    if (theme === "light") {
      icon.textContent = "☾";
      label.textContent = "Sötét téma";
    } else {
      icon.textContent = "☀";
      label.textContent = "Világos téma";
    }
    try { localStorage.setItem(THEME_KEY, theme); } catch {}
  }

  function switchView(view) {
    state.view = view;
    document.querySelectorAll(".view").forEach((el) => el.classList.remove("active"));
    document.getElementById(`view-${view}`)?.classList.add("active");
    document.querySelectorAll(".nav-btn").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.view === view);
    });
    // Close sidebar on mobile after navigation
    document.getElementById("sidebar")?.classList.remove("open");

    if (view === "flashcards") buildFlashcards();
    if (view === "quiz" && !state.quiz) startQuiz();
    if (view === "topics") {
      renderTopicsList();
      renderTopicDetail();
    }
    if (view === "pareto") renderPareto();
    window.scrollTo({ top: 0, behavior: "smooth" });
    updateHelpModalContent(view);
  }

  function updateProgressUI() {
    const total = KB.topics.length || 1;
    const mastered = KB.topics.filter((t) => getStatus(t.id) === "mastered").length;
    const review = KB.topics.filter((t) => getStatus(t.id) === "review").length;
    const pct = Math.round((mastered / total) * 100);
    document.getElementById("sidebarProgressPct").textContent = `${pct}%`;
    document.getElementById("sidebarProgressBar").style.width = `${pct}%`;
    document.getElementById("sidebarProgressMeta").textContent =
      `${mastered} / ${total} elsajátítva · ${review} ismétlendő`;
  }

  function renderDashboard() {
    const totalTopics = KB.topics.length;
    const derivCount = KB.topics.filter((t) => t.requires_derivation).length;
    const mastered = KB.topics.filter((t) => getStatus(t.id) === "mastered").length;
    const examsCount = KB.exams.summary?.past_exams_count ?? 31;
    const fakCount = KB.exams.summary?.fakzh_count ?? 25;

    document.getElementById("dashboardStats").innerHTML = `
      <div class="stat-card">
        <div class="stat-label">Szóbeli tételek</div>
        <div class="stat-value">${totalTopics}</div>
        <div class="stat-sub">${mastered} már elsajátítva</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Kötelező levezetés</div>
        <div class="stat-value">${derivCount}</div>
        <div class="stat-sub">Hiánya automatikus &lt;40%</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Feldolgozott vizsgasor</div>
        <div class="stat-value">${examsCount}</div>
        <div class="stat-sub">+ ${fakCount} fakZH feladatsor</div>
      </div>
      <div class="stat-card">
        <div class="stat-label">Villámkártyák</div>
        <div class="stat-value">${KB.topics.reduce((a, t) => a + (t.flashcards?.length || 0), 0)}</div>
        <div class="stat-sub">Képletekkel &amp; definíciókkal</div>
      </div>
    `;

    const derivEl = document.getElementById("derivationList");
    derivEl.innerHTML = KB.topics
      .filter((t) => t.requires_derivation)
      .map(
        (t) => `
        <button class="deriv-item" data-open-topic="${t.id}">
          <span><strong>${t.id}.</strong> ${esc(t.title)}</span>
          <span class="badge badge-danger">Levezetés</span>
        </button>`
      )
      .join("");
    derivEl.querySelectorAll("[data-open-topic]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.selectedTopicId = Number(btn.dataset.openTopic);
        switchView("topics");
      });
    });

    const top = (KB.exams.topic_ranking || []).slice(0, 8);
    renderBarChart(document.getElementById("dashboardTopTopics"), top);
  }

  function renderBarChart(container, items) {
    const maxTotal = Math.max(1, ...items.map((x) => x.total || (x.exam_docs + x.fakzh_docs)));
    container.innerHTML = items
      .map((item) => {
        const ex = item.exam_docs ?? 0;
        const fk = item.fakzh_docs ?? 0;
        const tot = ex + fk;
        const exPct = (ex / maxTotal) * 100;
        const fkPct = (fk / maxTotal) * 100;
        return `
          <div class="bar-row">
            <div class="bar-label" data-open-topic="${item.id}" title="${esc(item.title)}">
              <strong>${item.id}.</strong> ${esc(item.title)}
            </div>
            <div class="bar-track" title="Vizsga: ${ex}/31 · fakZH: ${fk}/25">
              <div class="bar-seg-exam" style="width:${exPct}%"></div>
              <div class="bar-seg-fak" style="width:${fkPct}%"></div>
            </div>
            <div class="bar-count">${ex} + ${fk} = ${tot}</div>
          </div>`;
      })
      .join("");
    container.querySelectorAll("[data-open-topic]").forEach((el) => {
      el.addEventListener("click", () => {
        state.selectedTopicId = Number(el.dataset.openTopic);
        switchView("topics");
      });
    });
  }

  function filteredTopics() {
    const q = state.topicQuery.trim().toLowerCase();
    let res = KB.topics.filter((t) => {
      if (state.topicFilter === "derivation" && !t.requires_derivation) return false;
      if (state.topicFilter === "high" && (t.exam_hits + t.fakzh_hits) < 40) return false;
      if (state.topicFilter === "review" && getStatus(t.id) !== "review") return false;
      if (state.topicFilter === "mastered" && getStatus(t.id) !== "mastered") return false;
      if (q) {
        const hay = [
          t.title,
          t.prompt,
          t.summary,
          ...(t.key_concepts || []).map((c) => `${c.term} ${c.definition}`),
          ...(t.formulas || []).map((f) => `${f.name} ${f.description}`),
        ]
          .join(" ")
          .toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    if (state.topicRoadmapOrdered) {
      res.sort((a, b) => {
        // Derivations first or high hits
        const scoreA = (a.requires_derivation ? 10 : 0) + (a.exam_hits || 0) + (a.fakzh_hits || 0);
        const scoreB = (b.requires_derivation ? 10 : 0) + (b.exam_hits || 0) + (b.fakzh_hits || 0);
        return scoreB - scoreA;
      });
    }
    return res;
  }

  function renderTopicsList() {
    const list = filteredTopics();
    const container = document.getElementById("topicsList");
    if (!list.length) {
      container.innerHTML = `<div class="card muted small">Nincs találat a szűrőre.</div>`;
      return;
    }
    if (!list.some((t) => t.id === state.selectedTopicId)) {
      state.selectedTopicId = list[0].id;
    }
    container.innerHTML = list
      .map((t) => {
        const st = getStatus(t.id);
        return `
          <button class="topic-row ${t.id === state.selectedTopicId ? "active" : ""}" data-tid="${t.id}">
            <div class="topic-row-top">
              <span class="topic-num">${String(t.id).padStart(2, "0")}. TÉTEL</span>
              <span class="status-dot ${st}" title="${st}"></span>
            </div>
            <div class="topic-row-title">${esc(t.title)}</div>
            <div class="topic-row-meta">
              ${t.requires_derivation ? `<span class="badge badge-danger">Levezetés</span>` : ""}
              <span>Vizsga: ${t.exam_hits}/31</span>
              <span>fakZH: ${t.fakzh_hits}/25</span>
            </div>
          </button>`;
      })
      .join("");
    container.querySelectorAll(".topic-row").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.selectedTopicId = Number(btn.dataset.tid);
        renderTopicsList();
        renderTopicDetail();
      });
    });
  }

  function renderTopicDetail() {
    const t = KB.topics.find((x) => x.id === state.selectedTopicId) || KB.topics[0];
    const el = document.getElementById("topicDetail");
    if (!t) {
      el.innerHTML = `<p class="muted">Nincs betöltött tételadat.</p>`;
      return;
    }
    const st = getStatus(t.id);

    const formulasHtml = (t.formulas || []).length
      ? `<div class="section-block">
          <h3>Legfontosabb képletek</h3>
          <div class="formula-grid">
            ${t.formulas
              .map(
                (f) => `
              <div class="formula-card">
                <div class="formula-name">${esc(f.name)}</div>
                <div class="formula-math">${latexBlock(f.latex)}</div>
                <div class="formula-desc">${esc(f.description)}</div>
              </div>`
              )
              .join("")}
          </div>
        </div>`
      : "";

    const derivHtml = (t.derivation_steps || []).length
      ? `<div class="section-block">
          <h3>${t.requires_derivation ? "Kötelező levezetés lépésről lépésre" : "Összefüggés / levezetés váza"}</h3>
          <div class="step-list">
            ${t.derivation_steps
              .map(
                (s, idx) => `
              <div class="step-item">
                <div class="step-head">${idx + 1}. ${esc(s.step)}</div>
                <div class="small muted">${esc(s.explanation)}</div>
                ${s.latex ? `<div class="step-math">${latexBlock(s.latex)}</div>` : ""}
              </div>`
              )
              .join("")}
          </div>
        </div>`
      : "";

    const conceptsHtml = (t.key_concepts || []).length
      ? `<div class="section-block">
          <h3>Kulcsfogalmak &amp; definíciók</h3>
          <div class="concepts-accordion-list">
            ${t.key_concepts
              .map(
                (c) => `
              <details class="concept-accordion-card">
                <summary class="concept-term-sum">${esc(c.term)}</summary>
                <div class="concept-def-content">${esc(c.definition)}</div>
              </details>`
              )
              .join("")}
          </div>
        </div>`
      : "";

    const questionsHtml = (t.flashcards || []).length
      ? `<div class="section-block">
          <h3>Ellenőrző kérdések &amp; tétel lebontás</h3>
          <div class="topic-questions-list">
            ${t.flashcards
              .map(
                (fc, idx) => `
              <details class="topic-q-card">
                <summary class="topic-q-head">${idx + 1}. kérdés: ${esc(fc.q)}</summary>
                <div class="topic-q-body"><strong>Válasz:</strong> ${esc(fc.a)}</div>
              </details>`
              )
              .join("")}
          </div>
        </div>`
      : "";

    const condHtml = (t.validity_conditions || []).length
      ? `<div class="section-block">
          <h3>Fizikai alapelv és érvényességi feltételek</h3>
          <ul class="bullet-list">${t.validity_conditions.map((c) => `<li>${esc(c)}</li>`).join("")}</ul>
        </div>`
      : "";

    const figHtml = (t.figures || []).length
      ? `<div class="section-block">
          <h3>Kapcsolódó ábrák az előadásból</h3>
          <div class="figures-grid">
            ${t.figures
              .map(
                (f) => `
              <figure class="fig-card" data-img="${esc(f.path)}" data-caption="${esc(f.caption)}">
                <img src="${esc(f.path)}" alt="${esc(f.caption)}" loading="lazy" />
                <figcaption class="fig-caption">${esc(f.caption)}</figcaption>
              </figure>`
              )
              .join("")}
          </div>
        </div>`
      : "";

    const pitfallHtml = (t.pitfalls || []).length
      ? `<div class="section-block">
          <h3>Tipikus vizsgahibák / buktatók</h3>
          <ul class="bullet-list pitfall-list">${t.pitfalls.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
        </div>`
      : "";

    const srcHtml = (t.sources || []).length
      ? `<div class="section-block">
          <h3>Források</h3>
          <div class="source-pills">${t.sources.map((s) => `<span class="source-pill">${esc(s)}</span>`).join("")}</div>
        </div>`
      : "";

    el.innerHTML = `
      <div class="detail-header">
        <div class="detail-badges">
          <span class="badge">${t.id}. tétel</span>
          ${t.requires_derivation ? `<span class="badge badge-danger">Kötelező levezetés</span>` : `<span class="badge badge-teal">Elméleti / fogalmi</span>`}
          <span class="badge badge-ok">Vizsgasor: ${t.exam_hits}/31</span>
          <span class="badge">fakZH: ${t.fakzh_hits}/25</span>
        </div>
        <h2>${esc(t.title)}</h2>
        <div class="official-prompt">${esc(t.prompt)}</div>
        <div class="mastery-bar">
          <button class="mastery-btn ${st === "unseen" ? "active" : ""}" data-status="unseen">Még nem tanultam</button>
          <button class="mastery-btn ${st === "review" ? "active" : ""}" data-status="review">Ismétlendő</button>
          <button class="mastery-btn ${st === "mastered" ? "active" : ""}" data-status="mastered">Tudom ✓</button>
        </div>
      </div>

      <div class="section-block">
        <h3>Rövid vizsgaösszefoglaló</h3>
        <p>${esc(t.summary)}</p>
      </div>
      ${formulasHtml}
      ${condHtml}
      ${derivHtml}
      ${conceptsHtml}
      ${figHtml}
      ${pitfallHtml}
      ${questionsHtml}
      ${srcHtml}
    `;

    el.querySelectorAll(".mastery-btn").forEach((btn) => {
      btn.addEventListener("click", () => setStatus(t.id, btn.dataset.status));
    });
    el.querySelectorAll(".fig-card").forEach((card) => {
      card.addEventListener("click", () => openLightbox(card.dataset.img, card.dataset.caption));
    });
    renderMath(el);
  }

  // Flashcards
  function populateFlashcardSelect() {
    const sel = document.getElementById("fcTopicSelect");
    KB.topics.forEach((t) => {
      const opt = document.createElement("option");
      opt.value = String(t.id);
      opt.textContent = `${t.id}. ${t.title}`;
      sel.appendChild(opt);
    });
  }

  function buildFlashcards() {
    const val = document.getElementById("fcTopicSelect").value;
    let pool = KB.topics;
    if (val === "derivation") pool = KB.topics.filter((t) => t.requires_derivation);
    else if (val === "review") pool = KB.topics.filter((t) => getStatus(t.id) === "review");
    else if (val === "due") {
      const now = Date.now();
      pool = KB.topics.filter((t) => {
        return (t.flashcards || []).some((fc) => {
          const k = `${t.id}-${fc.q}`;
          const d = state.srData[k]?.due || 0;
          return d <= now;
        });
      });
    }
    else if (val !== "all") pool = KB.topics.filter((t) => String(t.id) === val);

    const cards = [];
    pool.forEach((t) => {
      (t.flashcards || []).forEach((fc) => {
        if (val === "due") {
          const k = `${t.id}-${fc.q}`;
          const d = state.srData[k]?.due || 0;
          if (d > Date.now()) return;
        }
        cards.push({ topicId: t.id, topicTitle: t.title, q: fc.q, a: fc.a });
      });
    });
    state.fcCards = cards;
    state.fcIndex = 0;
    renderFlashcard();
    const srActions = document.getElementById("fcSrActions");
    if (srActions) srActions.style.display = (val === "due") ? "flex" : "none";
  }

  function renderFlashcard() {
    const fcEl = document.getElementById("flashcard");
    fcEl.classList.remove("flipped");
    const counter = document.getElementById("fcCounter");
    if (!state.fcCards.length) {
      counter.textContent = "0 / 0";
      document.getElementById("fcFrontTag").textContent = "Üres";
      document.getElementById("fcFrontText").textContent = "Ehhez a szűrőhöz nincs villámkártya.";
      document.getElementById("fcBackText").textContent = "";
      document.getElementById("fcBackMeta").textContent = "";
      return;
    }
    const c = state.fcCards[state.fcIndex];
    counter.textContent = `${state.fcIndex + 1} / ${state.fcCards.length}`;
    document.getElementById("fcFrontTag").textContent = `${c.topicId}. tétel`;
    document.getElementById("fcFrontText").textContent = c.q;
    document.getElementById("fcBackText").textContent = c.a;
    document.getElementById("fcBackMeta").textContent = c.topicTitle;
    renderMath(fcEl);
  }

  // Quiz
  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function startQuiz() {
    const allCards = [];
    KB.topics.forEach((t) => {
      (t.flashcards || []).forEach((fc) => {
        allCards.push({ topicId: t.id, topicTitle: t.title, q: fc.q, a: fc.a });
      });
    });
    const chosen = shuffle(allCards).slice(0, 10).map((c) => {
      const distractors = shuffle(allCards.filter((x) => x.a !== c.a)).slice(0, 3).map((x) => x.a);
      return { ...c, options: shuffle([c.a, ...distractors]), picked: null };
    });
    state.quiz = { questions: chosen, index: 0, score: 0 };
    renderQuiz();
  }

  function renderQuiz() {
    const box = document.getElementById("quizBox");
    const qz = state.quiz;
    if (!qz || !qz.questions.length) {
      box.innerHTML = `<p class="muted">Nincs elég adat kvízhez.</p>`;
      return;
    }
    if (qz.index >= qz.questions.length) {
      const pct = Math.round((qz.score / qz.questions.length) * 100);
      box.innerHTML = `
        <h2>Kvíz eredmény: ${qz.score} / ${qz.questions.length} (${pct}%)</h2>
        <p class="muted">Érdemes a hibás kérdésekhez tartozó tételeket „Ismétlendő”-re állítani.</p>
        <div class="card-actions" style="margin-top:14px">
          <button class="btn btn-primary" id="quizRestartBtn">Új kvíz indítása</button>
          <button class="btn btn-secondary" data-goto="topics">Vissza a tételekhez</button>
        </div>`;
      box.querySelector("#quizRestartBtn").addEventListener("click", startQuiz);
      box.querySelector("[data-goto]").addEventListener("click", () => switchView("topics"));
      return;
    }
    const q = qz.questions[qz.index];
    box.innerHTML = `
      <div class="card-head">
        <span class="badge">${q.topicId}. tétel · ${esc(q.topicTitle)}</span>
        <span class="muted small">${qz.index + 1} / ${qz.questions.length} · Pont: ${qz.score}</span>
      </div>
      <h2 style="font-size:1.18rem;margin:8px 0">${esc(q.q)}</h2>
      <div class="quiz-options">
        ${q.options
          .map((opt, idx) => {
            let cls = "quiz-opt";
            if (q.picked !== null) {
              if (opt === q.a) cls += " correct";
              else if (idx === q.picked) cls += " wrong";
            }
            return `<button class="${cls}" data-opt="${idx}" ${q.picked !== null ? "disabled" : ""}>${esc(opt)}</button>`;
          })
          .join("")}
      </div>
      <div class="card-actions">
        ${q.picked !== null ? `<button class="btn btn-primary" id="quizNextBtn">${qz.index + 1 === qz.questions.length ? "Eredmény megtekintése" : "Következő kérdés →"}</button>` : ""}
        <button class="btn btn-secondary" id="quizRestartBtn">Újrakezdés</button>
      </div>`;
    box.querySelectorAll("[data-opt]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const idx = Number(btn.dataset.opt);
        q.picked = idx;
        if (q.options[idx] === q.a) qz.score++;
        renderQuiz();
      });
    });
    box.querySelector("#quizNextBtn")?.addEventListener("click", () => {
      qz.index++;
      renderQuiz();
    });
    box.querySelector("#quizRestartBtn")?.addEventListener("click", startQuiz);
    renderMath(box);
  }

  // Exams view
  function renderPareto() {
    const el = document.getElementById("paretoContent");
    const P = window.ARAMLASTAN_PARETO;
    if (!el || !P) return;

    const mapRows = (P.scoreMap || []).map((row) => `
      <tr>
        <td><strong>P${row.level}</strong></td>
        <td>${esc(row.label)}</td>
        <td>${row.share}%</td>
        <td><strong>${row.cumulative}%</strong></td>
        <td>${esc(row.note)}</td>
      </tr>
    `).join("");

    const groupsHtml = (P.groups || []).map((g) => {
      const tasksHtml = (g.tasks || []).map((t) => `
        <div class="card pareto-task">
          <div class="pareto-task-head">
            <div>
              <h3>${esc(t.title)}</h3>
              <span class="badge">${esc(t.freq)}</span>
            </div>
            <button class="btn-secondary" data-open-topic="${t.topicId}">Tétel #${t.topicId} megnyitása</button>
          </div>
          <div class="pareto-grid">
            <div>
              <h4>1. Képletkártya – Fejből tudandó</h4>
              <ul>${(t.formulasMemory || []).map((f) => `<li>${f}</li>`).join("")}</ul>
            </div>
            <div>
              <h4>Segédlapról kikereshető</h4>
              <ul>${(t.formulasSheet || []).map((f) => `<li>${f}</li>`).join("")}</ul>
            </div>
          </div>
          <h4>2. Általános megoldási recept</h4>
          <ol>${(t.recipe || []).map((s) => `<li>${s}</li>`).join("")}</ol>
          <h4>3. Tipikus buktatók</h4>
          <ul>${(t.pitfalls || []).map((p) => `<li>${p}</li>`).join("")}</ul>
          ${t.twists && t.twists.length ? `
            <h4>Vizsgai csavarok és variációk</h4>
            <ul>${t.twists.map(tw => `<li>${tw}</li>`).join("")}</ul>
          ` : ""}
          ${t.examLinks && t.examLinks.length ? `
            <h4>Kapcsolódó vizsgasor feladatok (forrás PDF-ek):</h4>
            <ul>${t.examLinks.map(l => `<li><a href="${encodeURI(l.path)}" target="_blank" rel="noopener">${esc(l.title)} ↗</a></li>`).join("")}</ul>
          ` : ""}
          <h4>4. Mintamegoldás</h4>
          <p><strong>Feladat:</strong> ${t.example?.prompt || ""}</p>
          <ol>${(t.example?.steps || []).map((s) => `<li>${s}</li>`).join("")}</ol>
          <h4>5. Aktív ellenőrzés (megoldás nélkül!)</h4>
          <div class="pareto-practice">
            <p>${t.practice?.prompt || ""}</p>
            <p class="pareto-hint"><em>Tipp:</em> ${t.practice?.hint || ""}</p>
            <details class="pareto-reveal">
              <summary>Önellenőrző megoldás mutatása</summary>
              <p>${t.practice?.checkSolution || ""}</p>
            </details>
          </div>
        </div>
      `).join("");

      const quizHtml = (g.flashQuiz || []).length ? `
        <div class="card pareto-quiz">
          <h4>Szintzáró villámellenőrzés (${esc(g.badge)})</h4>
          ${(g.flashQuiz || []).map((q) => `
            <details class="pareto-reveal">
              <summary>${q.q}</summary>
              <p>${q.a}</p>
            </details>
          `).join("")}
        </div>
      ` : "";

      return `
        <section class="pareto-group">
          <h2><span class="badge">${esc(g.badge)}</span> ${esc(g.title)}</h2>
          ${tasksHtml}
          ${quizHtml}
        </section>
      `;
    }).join("");

    el.innerHTML = `
      <div class="card">
        <h3>80/20 Kumulált Ponttérkép</h3>
        <p class="subtitle">${esc(P.thresholdNote || "")}</p>
        <div class="table-wrap">
          <table class="data-table">
            <thead>
              <tr><th>Szint</th><th>Kategória</th><th>Részarány</th><th>Kumulált</th><th>Fókusz</th></tr>
            </thead>
            <tbody>${mapRows}</tbody>
          </table>
        </div>
      </div>
      ${groupsHtml}
    `;

    el.querySelectorAll("[data-open-topic]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.selectedTopicId = Number(btn.dataset.openTopic);
        switchView("topics");
      });
    });

    renderMath(el);
  }

  function initExamsView() {
    renderBarChart(document.getElementById("examsBarChart"), KB.exams.topic_ranking || []);
    const years = [...new Set((KB.exams.items || []).map((x) => x.year))].sort().reverse();
    const yearSel = document.getElementById("examYearFilter");
    years.forEach((y) => {
      const o = document.createElement("option");
      o.value = y;
      o.textContent = y;
      yearSel.appendChild(o);
    });
    const topSel = document.getElementById("examTopicFilter");
    KB.topics.forEach((t) => {
      const o = document.createElement("option");
      o.value = String(t.id);
      o.textContent = `${t.id}. ${t.title}`;
      topSel.appendChild(o);
    });
    ["examKindFilter", "examYearFilter", "examTopicFilter"].forEach((id) => {
      document.getElementById(id).addEventListener("change", renderExamsTable);
    });
    renderExamsTable();
  }

  function renderExamsTable() {
    const kind = document.getElementById("examKindFilter").value;
    const year = document.getElementById("examYearFilter").value;
    const tid = document.getElementById("examTopicFilter").value;
    const items = (KB.exams.items || []).filter((it) => {
      if (kind !== "all" && it.kind !== kind) return false;
      if (year !== "all" && it.year !== year) return false;
      if (tid !== "all" && !(it.topic_ids || []).includes(Number(tid))) return false;
      return true;
    });
    document.getElementById("examCountLabel").textContent = `${items.length} találat`;
    document.getElementById("examsTableBody").innerHTML = items
      .map(
        (it) => `
        <tr>
          <td><span class="badge ${it.kind === "vizsga" ? "" : "badge-teal"}">${it.kind === "vizsga" ? "Vizsga" : "fakZH"}</span></td>
          <td>${esc(it.year)}</td>
          <td>${esc(it.title)}</td>
          <td>${it.pages}</td>
          <td>${(it.topic_ids || []).slice(0, 6).map((id) => `<span class="source-pill">${id}</span>`).join(" ")}</td>
          <td><a href="${encodeURI(it.pdf_path)}" target="_blank" rel="noopener">PDF ↗</a></td>
        </tr>`
      )
      .join("");
  }

  // Lightbox
  function openLightbox(src, caption) {
    document.getElementById("lightboxImg").src = src;
    document.getElementById("lightboxCaption").textContent = caption || "";
    const lb = document.getElementById("lightbox");
    lb.classList.add("open");
    lb.setAttribute("aria-hidden", "false");
  }

  function closeLightbox() {
    const lb = document.getElementById("lightbox");
    lb.classList.remove("open");
    lb.setAttribute("aria-hidden", "true");
  }

  function bindEvents() {
    document.querySelectorAll(".nav-btn").forEach((btn) => {
      btn.addEventListener("click", () => switchView(btn.dataset.view));
    });
    document.querySelectorAll("[data-goto]").forEach((btn) => {
      btn.addEventListener("click", () => switchView(btn.dataset.goto));
    });

    document.getElementById("themeToggle").addEventListener("click", () => {
      const curr = document.documentElement.getAttribute("data-theme") || "dark";
      applyTheme(curr === "dark" ? "light" : "dark");
    });

    document.getElementById("topicSearch").addEventListener("input", (e) => {
      state.topicQuery = e.target.value;
      renderTopicsList();
    });
    document.querySelectorAll("#topicFilters .chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        document.querySelectorAll("#topicFilters .chip").forEach((c) => c.classList.remove("active"));
        chip.classList.add("active");
        state.topicFilter = chip.dataset.filter;
        renderTopicsList();
      });
    });

    document.getElementById("fcTopicSelect").addEventListener("change", buildFlashcards);
    document.getElementById("fcShuffleBtn").addEventListener("click", () => {
      state.fcCards = shuffle(state.fcCards);
      state.fcIndex = 0;
      renderFlashcard();
    });
    document.getElementById("flashcard").addEventListener("click", () => {
      document.getElementById("flashcard").classList.toggle("flipped");
    });
    document.getElementById("fcPrevBtn").addEventListener("click", () => {
      if (!state.fcCards.length) return;
      state.fcIndex = (state.fcIndex - 1 + state.fcCards.length) % state.fcCards.length;
      renderFlashcard();
    });
    document.getElementById("fcNextBtn").addEventListener("click", () => {
      if (!state.fcCards.length) return;
      state.fcIndex = (state.fcIndex + 1) % state.fcCards.length;
      renderFlashcard();
    });
    document.getElementById("fcMarkReviewBtn").addEventListener("click", () => {
      const c = state.fcCards[state.fcIndex];
      if (c) setStatus(c.topicId, "review");
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeLightbox();
      if (state.view !== "flashcards") return;
      if (e.target.tagName === "INPUT" || e.target.tagName === "SELECT") return;
      if (e.code === "Space") {
        e.preventDefault();
        document.getElementById("flashcard").classList.toggle("flipped");
      } else if (e.key === "ArrowRight") {
        document.getElementById("fcNextBtn").click();
      } else if (e.key === "ArrowLeft") {
        document.getElementById("fcPrevBtn").click();
      }
    });

    document.getElementById("lightboxClose").addEventListener("click", closeLightbox);
    document.getElementById("lightbox").addEventListener("click", (e) => {
      if (e.target.id === "lightbox") closeLightbox();
    });
  }

  // Init
  const savedTheme = (() => { try { return localStorage.getItem(THEME_KEY); } catch { return null; } })();
  applyTheme(savedTheme || "dark");
  bindEvents();
  updateProgressUI();
  renderDashboard();
  populateFlashcardSelect();
  initExamsView();
  window.addEventListener("load", () => renderMath(document.body));

  // Pomodoro timer logic
  let pomodoroInterval = null;

  function playBeep() {
    try {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (!AudioCtx) return;
      const ctx = new AudioCtx();
      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = "sine";
      osc.frequency.setValueAtTime(880, ctx.currentTime);
      gain.gain.setValueAtTime(0.3, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 1.5);
      osc.connect(gain);
      gain.connect(ctx.destination);
      osc.start();
      osc.stop(ctx.currentTime + 1.5);
    } catch {}
  }

  function updatePomodoroUI() {
    const min = Math.floor(state.pomodoro.seconds / 60);
    const sec = state.pomodoro.seconds % 60;
    const timeStr = `${String(min).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;
    const disp = document.getElementById("pomodoroTime");
    if (disp) disp.textContent = timeStr;

    const modeIcon = document.getElementById("pomodoroModeIcon");
    const modeLabel = document.getElementById("pomodoroModeLabel");
    if (state.pomodoro.mode === "break") {
      if (modeIcon) { modeIcon.textContent = "☕"; modeIcon.title = "Fázis: Pihenő"; }
      if (modeLabel) modeLabel.textContent = "☕ Pihenő fázis";
    } else {
      if (modeIcon) { modeIcon.textContent = "🧠"; modeIcon.title = "Fázis: Tanulás"; }
      if (modeLabel) modeLabel.textContent = "🧠 Tanulás fázis";
    }

    const startBtn = document.getElementById("pomodoroStartBtn");
    if (startBtn) {
      startBtn.textContent = pomodoroInterval ? "Szünet" : "Start";
    }

    const studyInput = document.getElementById("pomodoroStudyInput");
    if (studyInput && document.activeElement !== studyInput) {
      studyInput.value = state.pomodoro.studyMins || 25;
    }
    const breakInput = document.getElementById("pomodoroBreakInput");
    if (breakInput && document.activeElement !== breakInput) {
      breakInput.value = state.pomodoro.breakMins || 5;
    }

    const str = document.getElementById("pomodoroStreak");
    if (str) str.textContent = `Napi: ${state.pomodoro.count || 0} (Lánc: ${state.pomodoro.streak || 0} nap)`;
  }

  function savePomodoroState() {
    try {
      localStorage.setItem("aramlastan_pomodoro_v1", JSON.stringify(state.pomodoro));
    } catch {}
  }

  // Check streak date on boot
  (() => {
    const today = new Date().toISOString().slice(0, 10);
    if (state.pomodoro.lastDate) {
      const lastD = new Date(state.pomodoro.lastDate);
      const curD = new Date(today);
      const diffDays = Math.round((curD - lastD) / (1000 * 60 * 60 * 24));
      if (diffDays > 1) {
        state.pomodoro.streak = 0;
        state.pomodoro.count = 0;
      }
    }
  })();

  const popup = document.getElementById("pomodoroPopup");
  document.getElementById("pomodoroSettingsToggle")?.addEventListener("click", (e) => {
    e.stopPropagation();
    if (popup) popup.style.display = popup.style.display === "none" ? "flex" : "none";
  });
  document.getElementById("pomodoroTime")?.addEventListener("click", (e) => {
    e.stopPropagation();
    if (popup) popup.style.display = popup.style.display === "none" ? "flex" : "none";
  });
  document.getElementById("pomodoroModeIcon")?.addEventListener("click", (e) => {
    e.stopPropagation();
    if (popup) popup.style.display = popup.style.display === "none" ? "flex" : "none";
  });
  document.getElementById("pomodoroPopupClose")?.addEventListener("click", () => {
    if (popup) popup.style.display = "none";
  });
  document.addEventListener("click", (e) => {
    const floatWidget = document.getElementById("pomodoroFloat");
    if (floatWidget && !floatWidget.contains(e.target)) {
      if (popup) popup.style.display = "none";
    }
  });

  document.getElementById("pomodoroStudyInput")?.addEventListener("change", (e) => {
    const val = parseInt(e.target.value, 10);
    if (val > 0 && val <= 120) {
      state.pomodoro.studyMins = val;
      if (state.pomodoro.mode === "study" && !pomodoroInterval) {
        state.pomodoro.seconds = val * 60;
      }
      savePomodoroState();
      updatePomodoroUI();
    }
  });

  document.getElementById("pomodoroBreakInput")?.addEventListener("change", (e) => {
    const val = parseInt(e.target.value, 10);
    if (val > 0 && val <= 60) {
      state.pomodoro.breakMins = val;
      if (state.pomodoro.mode === "break" && !pomodoroInterval) {
        state.pomodoro.seconds = val * 60;
      }
      savePomodoroState();
      updatePomodoroUI();
    }
  });

  document.getElementById("pomodoroStartBtn")?.addEventListener("click", () => {
    if (pomodoroInterval) {
      clearInterval(pomodoroInterval);
      pomodoroInterval = null;
      updatePomodoroUI();
      return;
    }
    pomodoroInterval = setInterval(() => {
      if (state.pomodoro.seconds > 0) {
        state.pomodoro.seconds--;
      } else {
        clearInterval(pomodoroInterval);
        pomodoroInterval = null;
        playBeep();

        if (state.pomodoro.mode === "study") {
          const today = new Date().toISOString().slice(0, 10);
          if (state.pomodoro.lastDate !== today) {
            if (state.pomodoro.lastDate) {
              const lastD = new Date(state.pomodoro.lastDate);
              const curD = new Date(today);
              const diffDays = Math.round((curD - lastD) / (1000 * 60 * 60 * 24));
              if (diffDays === 1) {
                state.pomodoro.streak = (state.pomodoro.streak || 0) + 1;
              } else if (diffDays > 1) {
                state.pomodoro.streak = 1;
              }
            } else {
              state.pomodoro.streak = 1;
            }
            state.pomodoro.lastDate = today;
            state.pomodoro.count = 1;
          } else {
            state.pomodoro.count = (state.pomodoro.count || 0) + 1;
          }

          alert("Gratulálunk! Teljesítettél egy tanulási blokkot. Ideje pihenni!");
          state.pomodoro.mode = "break";
          state.pomodoro.seconds = (state.pomodoro.breakMins || 5) * 60;
        } else {
          alert("A pihenőidő lejárt! Vissza a tanuláshoz.");
          state.pomodoro.mode = "study";
          state.pomodoro.seconds = (state.pomodoro.studyMins || 25) * 60;
        }
      }
      savePomodoroState();
      updatePomodoroUI();
    }, 1000);
    updatePomodoroUI();
  });

  document.getElementById("pomodoroResetBtn")?.addEventListener("click", () => {
    if (pomodoroInterval) {
      clearInterval(pomodoroInterval);
      pomodoroInterval = null;
    }
    state.pomodoro.seconds = state.pomodoro.mode === "study"
      ? (state.pomodoro.studyMins || 25) * 60
      : (state.pomodoro.breakMins || 5) * 60;
    savePomodoroState();
    updatePomodoroUI();
  });

  document.getElementById("pomodoroNextBtn")?.addEventListener("click", () => {
    if (pomodoroInterval) {
      clearInterval(pomodoroInterval);
      pomodoroInterval = null;
    }
    if (state.pomodoro.mode === "study") {
      state.pomodoro.mode = "break";
      state.pomodoro.seconds = (state.pomodoro.breakMins || 5) * 60;
    } else {
      state.pomodoro.mode = "study";
      state.pomodoro.seconds = (state.pomodoro.studyMins || 25) * 60;
    }
    savePomodoroState();
    updatePomodoroUI();
  });

  updatePomodoroUI();

  // Exam timer logic
  let examTimerInterval = null;
  let examSecondsLeft = 0;
  function updateExamTimerDisplay() {
    const min = Math.floor(examSecondsLeft / 60);
    const sec = examSecondsLeft % 60;
    const el = document.getElementById("examTimerDisplay");
    if (el) el.textContent = `${String(min).padStart(2, "0")}:${String(sec).padStart(2, "0")}`;
  }

  document.getElementById("timerOralBtn")?.addEventListener("click", () => {
    if (examTimerInterval) {
      clearInterval(examTimerInterval);
      examTimerInterval = null;
    }
    examSecondsLeft = 15 * 60;
    const startBtn = document.getElementById("examTimerStartBtn");
    if (startBtn) startBtn.textContent = "Indítás";
    updateExamTimerDisplay();
  });
  document.getElementById("timerWrittenBtn")?.addEventListener("click", () => {
    if (examTimerInterval) {
      clearInterval(examTimerInterval);
      examTimerInterval = null;
    }
    examSecondsLeft = 120 * 60;
    const startBtn = document.getElementById("examTimerStartBtn");
    if (startBtn) startBtn.textContent = "Indítás";
    updateExamTimerDisplay();
  });
  document.getElementById("examTimerStartBtn")?.addEventListener("click", () => {
    if (examSecondsLeft <= 0) examSecondsLeft = 120 * 60;
    if (examTimerInterval) {
      clearInterval(examTimerInterval);
      examTimerInterval = null;
      document.getElementById("examTimerStartBtn").textContent = "Indítás";
      return;
    }
    document.getElementById("examTimerStartBtn").textContent = "Szünet";
    examTimerInterval = setInterval(() => {
      if (examSecondsLeft > 0) {
        examSecondsLeft--;
      } else {
        clearInterval(examTimerInterval);
        examTimerInterval = null;
        document.getElementById("examTimerStartBtn").textContent = "Indítás";
        alert("Lejárt a vizsgaidő!");
      }
      updateExamTimerDisplay();
    }, 1000);
  });
  document.getElementById("examTimerResetBtn")?.addEventListener("click", () => {
    if (examTimerInterval) { clearInterval(examTimerInterval); examTimerInterval = null; }
    examSecondsLeft = 0;
    document.getElementById("examTimerStartBtn").textContent = "Indítás";
    updateExamTimerDisplay();
  });

  // Roadmap sorting in topics
  document.getElementById("topicOrderRoadmapBtn")?.addEventListener("click", () => {
    state.topicRoadmapOrdered = !state.topicRoadmapOrdered;
    const btn = document.getElementById("topicOrderRoadmapBtn");
    if (state.topicRoadmapOrdered) {
      btn.textContent = "✓ Útiterv nézet aktív (Váltás eredetire)";
      btn.classList.add("btn-primary");
      btn.classList.remove("btn-secondary");
    } else {
      btn.textContent = "Útiterv rendezés";
      btn.classList.remove("btn-primary");
      btn.classList.add("btn-secondary");
    }
    renderTopicsList();
  });

  // --- UserHelp Modal & Context Help ---
  const helpModal = document.getElementById("helpModal");
  const helpModalBtn = document.getElementById("helpModalBtn");
  const helpModalClose = document.getElementById("helpModalClose");
  const helpContentBody = document.getElementById("helpContentBody");
  const helpTabs = document.querySelectorAll("#helpTabs .chip");

  const helpData = {
    dashboard: `
      <h3>Áttekintés & Haladás</h3>
      <p>Itt találod a vizsgafelkészítő központ összesített statisztikáit:</p>
      <ul>
        <li><strong>Szóbeli tételek:</strong> A 17 hivatalos tétel állapota és elsajátítási aránya.</li>
        <li><strong>Kötelező levezetések:</strong> Azok a kritikus tételek, amelyek hiánya automatikusan 40% alatti (sikertelen) osztályzatot eredményez a szóbeli vizsgán.</li>
        <li><strong>Pomodoro Fókusz Időzítő:</strong> Segít a fókuszált tanulásban (25 perces blokkok) és követi a napi tanulási láncodat (streak).</li>
      </ul>
    `,
    topics: `
      <h3>Szóbeli Tételek & Útiterv Rendezés</h3>
      <p>A BME Áramlástan 17 hivatalos szóbeli tétele részletes összefoglalókkal, képletekkel, ábrákkal és levezetésekkel.</p>
      <ul>
        <li><strong>Útiterv rendezés gomb:</strong> Ha bekapcsolod, a tételeket nem a tanszéki sorszám szerint, hanem az <strong>intelligens útiterv</strong> alapján (vizsgagyakoriság + kötelező levezetések súlyozása) rendezi sorba, így a legfontosabb tételeket tanulod meg először.</li>
        <li><strong>Állapotjelzők:</strong> Jelölheted a tételeket ismétlendőként vagy elsajátítottként.</li>
      </ul>
    `,
    flashcards: `
      <h3>Villámkártyák & Spaced Repetition</h3>
      <p>Interaktív kártyák a képletek, definíciók és alapelvek gyors felidézéséhez.</p>
      <ul>
        <li><strong>Spaced Repetition (Leitner-módszer):</strong> A válaszaid alapján (<em>„Nem ment”</em> vagy <em>„Tudtam”</em>) az algoritmus ütemezi az ismétléseket (1, 3 vagy 7 nap múlva), így a hosszú távú memóriádba égnek az ismeretek.</li>
      </ul>
    `,
    quiz: `
      <h3>Gyors Kvíz & Önellenőrzés</h3>
      <p>10 véletlenszerű kérdés a tudásod tesztelésére a legfontosabb definíciókból és tételkérdésekből.</p>
    `,
    exams: `
      <h3>Vizsgaelemzés & Vizsgaszimuláció</h3>
      <p>31 korábbi minta vizsgasor és 25 fakultatív ZH teljes témakör-térképezése.</p>
      <ul>
        <li><strong>Vizsgaszimuláció időzítő:</strong> Választhatsz Szóbeli (15 perc) vagy Írásbeli (120 perc) módot a vizsgakörülmények gyakorlásához.</li>
        <li><strong>PDF dokumentumok:</strong> Bármelyik vizsgasorra kattintva megnyithatod a hivatalos PDF-et.</li>
      </ul>
    `,
    pareto: `
      <h3>80/20 Pareto Vizsgatréning</h3>
      <p>A Pareto-elv alapján azokra a koncepciókra és feladattípusokra fókuszál, amelyek a vizsgapontok 80%-át hozzák a tanulási idő 20%-áért.</p>
    `
  };

  window.updateHelpModalContent = function(tabName) {
    helpTabs.forEach(tab => {
      tab.classList.toggle("active", tab.dataset.helptab === tabName);
    });
    helpContentBody.innerHTML = helpData[tabName] || helpData.dashboard;
  };

  helpModalBtn?.addEventListener("click", () => {
    helpModal.style.display = "flex";
    helpModal.setAttribute("aria-hidden", "false");
    updateHelpModalContent(state.view || "dashboard");
  });

  helpModalClose?.addEventListener("click", () => {
    helpModal.style.display = "none";
    helpModal.setAttribute("aria-hidden", "true");
  });

  helpModal?.addEventListener("click", (e) => {
    if (e.target === helpModal) {
      helpModal.style.display = "none";
      helpModal.setAttribute("aria-hidden", "true");
    }
  });

  helpTabs.forEach(tab => {
    tab.addEventListener("click", () => {
      const tabName = tab.dataset.helptab;
      updateHelpModalContent(tabName);
    });
  });

  // Mobile menu toggle
  const mobileMenuBtn = document.getElementById("mobileMenuBtn");
  const sidebar = document.getElementById("sidebar");
  mobileMenuBtn?.addEventListener("click", () => {
    sidebar?.classList.toggle("open");
  });
})();
