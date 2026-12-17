/* Use-case explorer. Spec: ORG-CATALOGUE-R013 to R018. Vanilla, no network:
   the page carries its own data (built and verified at publication). */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var D = JSON.parse(document.getElementById("uc-data").textContent);
  var root = document.getElementById("uc-app");
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var cases = D.cases;
  var byId = {};
  var alias = {};
  cases.forEach(function (c) {
    byId[c.id] = c;
    (c.aliases || []).forEach(function (a) { alias[a] = c.id; });
  });
  var state = { who: "", want: "", status: "", q: "" };

  function h(tag, attrs, kids) {
    var el = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) {
      var v = attrs[k];
      if (v === null || v === undefined || v === false) return;
      if (k === "class") el.className = v;
      else if (k === "text") el.textContent = v;
      else if (k.slice(0, 2) === "on") el.addEventListener(k.slice(2), v);
      else el.setAttribute(k, v === true ? "" : v);
    });
    (kids || []).forEach(function (kid) {
      if (kid === null || kid === undefined || kid === false) return;
      el.appendChild(typeof kid === "string" ? document.createTextNode(kid) : kid);
    });
    return el;
  }
  function clear(el) { while (el.firstChild) el.removeChild(el.firstChild); }
  function sys(id) { return D.systems[id] || { name: id, url: "#" }; }
  var STATUS = D.status;
  function badge(word, small) {
    var s = STATUS[word];
    return h("span", { class: "uc-badge uc-" + word + (small ? " uc-small" : ""), title: s.long, text: s.label });
  }
  var KIND = {
    read: { label: "Reads", icon: "\u25CE" },
    reason: { label: "Reasons", icon: "\u25C7" },
    act: { label: "Acts, after approval", icon: "\u25A0" }
  };

  /* ---------- routing: keep the old #uc-qN anchors working ---------- */
  function route() {
    var hash = decodeURIComponent(location.hash.replace(/^#/, ""));
    window.scrollTo(0, 0);
    if (!hash || hash === "/" ) return index();
    if (byId[hash]) return detail(byId[hash]);
    var key = hash.toLowerCase();
    if (alias[key]) { history.replaceState(null, "", "#" + alias[key]); return detail(byId[alias[key]]); }
    if (/^uc-q\d+$/.test(key)) return retired(key);
    return index();
  }

  /* ---------- index ---------- */
  function matches(c) {
    if (state.who && c.who.indexOf(state.who) < 0) return false;
    if (state.want && c.wants.indexOf(state.want) < 0) return false;
    if (state.status && c.avail.word !== state.status) return false;
    if (state.q) {
      var hay = (c.title + " " + c.question + " " + c.summary + " " +
        c.systems.map(function (s) { return sys(s).name; }).join(" ")).toLowerCase();
      var parts = state.q.toLowerCase().split(/\s+/).filter(Boolean);
      for (var i = 0; i < parts.length; i++) if (hay.indexOf(parts[i]) < 0) return false;
    }
    return true;
  }
  function card(c, big) {
    var a = h("a", { class: "uc-card" + (big ? " uc-feature" : ""), href: "#" + c.id }, [
      h("div", { class: "uc-card-top" }, [badge(c.avail.word, true), null]),
      h("h3", { text: c.title }),
      h("p", { class: "uc-card-sum", text: c.summary }),
      h("div", { class: "uc-card-sys" }, c.systems.slice(0, 5).map(function (s) { return h("span", { class: "uc-chip", text: sys(s).name }); })
        .concat(c.systems.length > 5 ? [h("span", { class: "uc-chip uc-more", text: "+" + (c.systems.length - 5) })] : [])),
      c.parallel > 1 ? h("p", { class: "uc-card-par", text: c.parallel + " systems asked at the same time" }) : null
    ]);
    return a;
  }
  function chips(list, key, allLabel) {
    var box = h("div", { class: "uc-chips", role: "group" });
    function one(id, label) {
      box.appendChild(h("button", {
        type: "button", class: "uc-fchip", "aria-pressed": String(state[key] === id), text: label,
        onclick: function () { state[key] = id; renderIndexBody(); syncChips(); }
      }));
    }
    one("", allLabel);
    list.forEach(function (x) { one(x.id, x.label); });
    return box;
  }
  function syncChips() {
    var groups = root.querySelectorAll(".uc-chips");
    var keys = ["who", "want", "status"];
    groups.forEach(function (g, i) {
      var vals = g.__vals;
      g.querySelectorAll("button").forEach(function (b, j) { b.setAttribute("aria-pressed", String(state[keys[i]] === vals[j])); });
    });
  }
  var bodyEl;
  function renderIndexBody() {
    clear(bodyEl);
    var list = cases.filter(matches);
    var filtered = state.who || state.want || state.status || state.q;
    if (!filtered) {
      bodyEl.appendChild(h("h2", { class: "uc-h2", text: "Start with these" }));
      bodyEl.appendChild(h("div", { class: "uc-grid uc-grid-feature" },
        cases.filter(function (c) { return c.featured; }).map(function (c) { return card(c, true); })));
      bodyEl.appendChild(h("h2", { class: "uc-h2", text: "More use cases" }));
      list = list.filter(function (c) { return !c.featured; });
    } else {
      bodyEl.appendChild(h("h2", { class: "uc-h2", text: list.length + (list.length === 1 ? " use case" : " use cases") }));
    }
    if (!list.length) {
      bodyEl.appendChild(h("p", { class: "uc-empty", text: "Nothing matches. Clear a filter or search for a system by name." }));
      return;
    }
    bodyEl.appendChild(h("div", { class: "uc-grid" }, list.map(function (c) { return card(c); })));
  }
  function index() {
    document.title = "Use cases: what you can ask and what comes back";
    clear(root);
    var who = chips(D.who, "who", "Anyone"); who.__vals = [""].concat(D.who.map(function (x) { return x.id; }));
    var want = chips(D.wants, "want", "Anything"); want.__vals = [""].concat(D.wants.map(function (x) { return x.id; }));
    var st = chips(Object.keys(STATUS).map(function (k) { return { id: k, label: STATUS[k].label }; }), "status", "Any state");
    st.__vals = [""].concat(Object.keys(STATUS));
    var search = h("input", {
      type: "search", class: "uc-search", placeholder: "Search by question or system, for example nextcloud", "aria-label": "Search use cases",
      value: state.q, oninput: function (e) { state.q = e.target.value; renderIndexBody(); }
    });
    bodyEl = h("div", { class: "uc-body" });
    root.appendChild(h("section", { class: "uc-hero" }, [
      h("p", { class: "uc-eyebrow", text: "Use cases" }),
      h("h1", { text: "Ask a question in plain words. Get an answer you can check." }),
      h("p", { class: "uc-lede", text: D.intro }),
      h("ol", { class: "uc-how" }, [
        h("li", null, [h("b", { text: "You ask." }), " For example: which project does this incident point to?"]),
        h("li", null, [h("b", { text: "Systems answer, together." }), " Each system that does not depend on another is asked at the same time."]),
        h("li", null, [h("b", { text: "You approve changes." }), " Reading is free; nothing is written until a person says yes."])
      ])
    ]));
    root.appendChild(h("section", { class: "uc-filters", "aria-label": "Find a use case" }, [
      search,
      h("div", { class: "uc-frow" }, [h("span", { class: "uc-flabel", text: "I am" }), who]),
      h("div", { class: "uc-frow" }, [h("span", { class: "uc-flabel", text: "I want to" }), want]),
      h("div", { class: "uc-frow" }, [h("span", { class: "uc-flabel", text: "Availability" }), st])
    ]));
    root.appendChild(bodyEl);
    renderIndexBody();
    syncChips();
    root.appendChild(h("p", { class: "uc-foot", text: D.foot }));
  }

  /* ---------- retired anchor ---------- */
  function retired(key) {
    clear(root);
    document.title = "Retired example";
    root.appendChild(h("section", { class: "uc-hero" }, [
      h("p", { class: "uc-eyebrow", text: "Retired example" }),
      h("h1", { text: "This example is no longer on the page" }),
      h("p", { class: "uc-lede", text: "The earlier version of this page held several hundred generated examples. Each one is checked now against the real connectors and agents, and the ones that could not be proven were removed. This was one of them (" + key.toUpperCase() + ")." }),
      h("p", null, [h("a", { class: "uc-btn", href: "#", text: "Browse the checked use cases" })])
    ]));
  }

  /* ---------- detail ---------- */
  function section(title, id, kids) {
    return h("section", { class: "uc-sec", id: id }, [h("h2", { class: "uc-h2", text: title })].concat(kids));
  }
  function techBox(rows) {
    return h("details", { class: "uc-tech" }, [
      h("summary", { text: "Technical detail" }),
      h("dl", null, rows.reduce(function (acc, r) { acc.push(h("dt", { text: r[0] }), h("dd", null, [r[1]])); return acc; }, []))
    ]);
  }
  function link(text, href, ext) {
    return h("a", { href: href, class: "uc-link", target: ext ? "_blank" : null, rel: ext ? "noopener" : null, text: text });
  }
  function detail(c) {
    document.title = c.title + " - Use cases";
    clear(root);
    root.appendChild(h("nav", { class: "uc-crumb", "aria-label": "Breadcrumb" }, [link("\u2190 All use cases", "#")]));
    root.appendChild(h("header", { class: "uc-dhead" }, [
      h("div", { class: "uc-dhead-badges" }, [badge(c.avail.word), null,
        h("span", { class: "uc-tag", text: c.whoLabels.join(", ") })]),
      h("h1", { text: c.title }),
      h("p", { class: "uc-lede", text: c.summary })
    ]));

    /* 1 the question + 2 the answer, side by side when wide */
    var q = h("blockquote", { class: "uc-q" }, [h("p", { text: c.question }), h("footer", { text: "Asked by: " + c.askedBy })]);
    var ans = c.answer;
    var ansEl = h("div", { class: "uc-answer" }, [
      h("p", { class: "uc-example-flag", text: "Example answer. Illustrative data, not a real result." }),
      h("p", { class: "uc-answer-intro", text: ans.intro }),
      h("ul", { class: "uc-stmts" }, ans.statements.map(function (s) {
        return h("li", null, [
          h("span", { text: s.text }),
          h("span", { class: "uc-ev" }, s.evidence.map(function (e) {
            return h("a", { class: "uc-evchip uc-k-" + e.kind, href: "#step-" + e.step, title: "Comes from this step: " + e.label,
              onclick: function (ev) { ev.preventDefault(); focusStep(e.step); }, text: e.label });
          }))
        ]);
      }))
    ]);
    root.appendChild(h("div", { class: "uc-two" }, [
      h("div", null, [h("h2", { class: "uc-h2", text: "The question" }), q]),
      h("div", null, [h("h2", { class: "uc-h2", text: "What comes back" }), ansEl])
    ]));

    /* 3 the flow */
    root.appendChild(section("How it is answered", "flow", [
      h("p", { class: "uc-sub", text: c.flowIntro }),
      legend(c),
      flow(c),
      h("div", { class: "uc-flow-actions" }, [
        h("button", { type: "button", class: "uc-btn uc-ghost", onclick: function () { replay(c); }, text: "Replay the order" })
      ])
    ]));

    /* 4 agents */
    root.appendChild(section("Who takes part", "agents", c.agents.length ? [
      h("p", { class: "uc-sub", text: "These are the agents the connectors and arbora already serve. Each is a written prompt; open one to read exactly what it is told." }),
      h("div", { class: "uc-agents" }, c.agents.map(agentCard))
    ] : [h("p", { class: "uc-sub", text: "No agent is needed: the engine answers from its own records." })]));

    /* 5 approvals */
    root.appendChild(section("What needs approval", "approval", c.approvals.length ? [
      h("p", { class: "uc-sub", text: "Reading never changes anything. Each change below waits for a person." }),
      h("ul", { class: "uc-appr" }, c.approvals.map(function (a) {
        return h("li", null, [
          h("b", { text: a.label }),
          h("p", null, ["Approved by ", h("b", { text: a.who }), "."]),
          h("div", null, a.rules.map(function (r) {
            return h("blockquote", { class: "uc-rule" }, [h("p", { text: "\u201C" + r.quote + "\u201D" }), h("footer", null, ["The rule, as written: ", link(r.source_label, r.source_url, true)])]);
          }))
        ]);
      }))
    ] : [h("p", { class: "uc-sub", text: "This use case only reads; nothing is changed." })]));

    /* 6 availability */
    root.appendChild(section("Does it work today?", "avail", [
      h("div", { class: "uc-avail uc-" + c.avail.word }, [
        h("div", null, [badge(c.avail.word), h("p", { class: "uc-avail-long", text: STATUS[c.avail.word].long })]),
        h("ul", null, c.avail.why.map(function (w) { return h("li", { text: w }); }))
      ])
    ]));

    /* 7 links */
    root.appendChild(section("Go further", "links", [
      h("div", { class: "uc-linkgrid" }, [
        h("div", null, [h("h3", { text: "The systems" })].concat(c.systems.map(function (s) {
          return h("p", null, [link(sys(s).name, sys(s).url, true), " ", h("span", { class: "uc-dim", text: sys(s).what })]);
        }))),
        h("div", null, [h("h3", { text: "The engine" }), h("p", null, [
          "The reasoning and joining happen in the engine. See where each capability sits on the ",
          link("architecture map", D.canopy), "."
        ])].concat(c.engineUsed.map(function (e) { return h("p", { class: "uc-dim", text: e.label }); }))),
        h("div", null, [h("h3", { text: "Run this question" }), runBox(c)])
      ])
    ]));

    root.appendChild(techBox(c.technical.map(function (t) { return [t[0], h("span", { text: t[1] })]; })));
    startMotion(c);
  }

  function runBox(c) {
    var text = c.question;
    var out = h("div", { class: "uc-run" }, [
      h("p", { text: "Ask arbora in plain words, through any connected assistant or its ask tool:" }),
      h("pre", { class: "uc-pre", text: text }),
      h("button", { type: "button", class: "uc-btn", text: "Copy the question", onclick: function (e) {
        if (navigator.clipboard) navigator.clipboard.writeText(text);
        e.target.textContent = "Copied";
      } })
    ]);
    out.appendChild(h("p", { class: "uc-dim", text: c.run.note }));
    return out;
  }

  function legend(c) {
    return h("ul", { class: "uc-legend", "aria-label": "How to read the steps" }, [
      h("li", null, [h("span", { class: "uc-swatch uc-k-read" }), " Reads from a system"]),
      h("li", null, [h("span", { class: "uc-swatch uc-k-reason" }), " Reasons over what was read"]),
      h("li", null, [h("span", { class: "uc-swatch uc-k-act" }), " Changes something, only after approval"]),
      h("li", null, [h("span", { class: "uc-swatch uc-k-join" }), " Connects two systems through a shared thing"])
    ]);
  }

  function stepCard(c, s) {
    var sysName = s.engine ? "Arbora engine" : sys(s.system).name;
    var waits = s.after.map(function (id) { return c.steps.filter(function (x) { return x.id === id; })[0]; });
    var el = h("div", { class: "uc-step uc-k-" + s.kind, id: "step-" + s.id, "data-step": s.id, tabindex: "0" }, [
      h("div", { class: "uc-step-head" }, [
        h("span", { class: "uc-step-n", text: String(s.n) }),
        h("span", { class: "uc-step-kind", text: KIND[s.kind].icon + " " + KIND[s.kind].label })
      ]),
      h("b", { class: "uc-step-label", text: s.label }),
      h("span", { class: "uc-chip", text: sysName }),
      s.planned ? h("span", { class: "uc-chip uc-planned-chip", text: "Planned" }) : null,
      waits.length ? h("p", { class: "uc-waits", text: "Waits for: " + waits.map(function (w) { return w.n + ". " + w.short; }).join("; ") })
        : h("p", { class: "uc-waits uc-go", text: "Starts right away" }),
      s.join ? h("p", { class: "uc-join" }, [h("span", { class: "uc-swatch uc-k-join" }), " Connects through: " + s.join]) : null,
      s.approval ? h("p", { class: "uc-lock", text: "\uD83D\uDD12 " + s.approval }) : null,
      techBox([["Tool or capability", h("code", { text: s.tool || s.crate || s.planned_row || "" })]].concat(s.records ? [["Record kind", h("code", { text: s.records })]] : []))
    ]);
    return el;
  }
  function flow(c) {
    var wrap = h("div", { class: "uc-flow", id: "uc-flow" });
    var cols = h("ol", { class: "uc-cols" });
    c.stages.forEach(function (ids, i) {
      var col = h("li", { class: "uc-col", "data-stage": i }, [
        h("p", { class: "uc-col-head", text: i === 0 ? (ids.length > 1 ? "Start together" : "Start") : "Then, once ready" })
      ]);
      ids.forEach(function (id) {
        var s = c.steps.filter(function (x) { return x.id === id; })[0];
        col.appendChild(stepCard(c, s));
      });
      cols.appendChild(col);
    });
    var svgEl = document.createElementNS(NS, "svg");
    svgEl.setAttribute("class", "uc-wires");
    svgEl.setAttribute("aria-hidden", "true");
    wrap.appendChild(svgEl);
    wrap.appendChild(cols);
    wrap.__c = c;
    return wrap;
  }
  function drawWires() {
    var wrap = document.getElementById("uc-flow");
    if (!wrap) return;
    var svg = wrap.querySelector("svg");
    var c = wrap.__c;
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var narrow = wrap.clientWidth < 820;
    wrap.classList.toggle("uc-narrow", narrow);
    if (narrow) { svg.style.display = "none"; return; }
    svg.style.display = "";
    var box = wrap.getBoundingClientRect();
    svg.setAttribute("width", wrap.scrollWidth);
    svg.setAttribute("height", wrap.scrollHeight);
    var defs = document.createElementNS(NS, "defs");
    defs.innerHTML = '<marker id="uc-arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L8,4 L0,8 z" fill="currentColor"/></marker>';
    svg.appendChild(defs);
    c.steps.forEach(function (s) {
      s.after.forEach(function (p, idx) {
        var a = wrap.querySelector('[data-step="' + p + '"]'), b = wrap.querySelector('[data-step="' + s.id + '"]');
        var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
        var x1 = ra.right - box.left, y1 = ra.top - box.top + ra.height / 2;
        var x2 = rb.left - box.left, y2 = rb.top - box.top + rb.height / 2 + (idx - (s.after.length - 1) / 2) * 8;
        var dx = Math.max(24, (x2 - x1) / 2);
        var path = document.createElementNS(NS, "path");
        path.setAttribute("d", "M" + x1 + "," + y1 + " C" + (x1 + dx) + "," + y1 + " " + (x2 - dx) + "," + y2 + " " + x2 + "," + y2);
        path.setAttribute("class", "uc-wire" + (s.kind === "act" ? " uc-wire-act" : "") + (s.join ? " uc-wire-join" : ""));
        path.setAttribute("marker-end", "url(#uc-arrow)");
        path.setAttribute("data-from", p);
        path.setAttribute("data-to", s.id);
        path.style.setProperty("--stage", String(stageOf(c, s.id)));
        path.style.setProperty("--len", String(Math.ceil(Math.abs(x2 - x1) + Math.abs(y2 - y1)) * 1.4 + 20));
        svg.appendChild(path);
      });
    });
  }
  function stageOf(c, id) {
    for (var i = 0; i < c.stages.length; i++) if (c.stages[i].indexOf(id) >= 0) return i;
    return 0;
  }
  function focusStep(id) {
    var el = document.getElementById("step-" + id);
    if (!el) return;
    el.scrollIntoView({ block: "center", behavior: reduce.matches ? "auto" : "smooth" });
    el.classList.add("uc-flash");
    setTimeout(function () { el.classList.remove("uc-flash"); }, 1600);
    el.focus({ preventScroll: true });
  }
  function startMotion(c) {
    drawWires();
    if (!reduce.matches) replay(c);
  }
  function replay(c) {
    var wrap = document.getElementById("uc-flow");
    if (!wrap || reduce.matches) return;
    wrap.classList.remove("uc-play");
    void wrap.offsetWidth;
    wrap.classList.add("uc-play");
    clearTimeout(wrap.__t);
    wrap.__t = setTimeout(function () { wrap.classList.remove("uc-play"); }, 2600);
  }
  window.addEventListener("resize", function () { drawWires(); });
  if (window.ResizeObserver) new ResizeObserver(function () { drawWires(); }).observe(root);

  /* ---------- agents ---------- */
  function agentCard(a) {
    var body = h("div", { class: "uc-prompt", hidden: true }, [
      h("p", { class: "uc-dim", text: "This is the prompt as it is served, read from " + a.source_label + "." }),
      a.goal ? h("div", null, [h("h4", { text: "Goal" }), h("p", { text: a.goal })]) : null,
      a.directive ? h("div", null, [h("h4", { text: "What it is told" }), h("p", { class: "uc-pre-text", text: a.directive })]) : null,
      a.workflow.length ? h("div", null, [h("h4", { text: "How it works" }), h("ol", null, a.workflow.map(function (w) { return h("li", { text: w }); }))]) : null,
      a.guardrails.length ? h("div", null, [h("h4", { text: "Its rules" }), h("ul", null, a.guardrails.map(function (w) { return h("li", { text: w }); }))]) : null,
      link("Read the source file", a.source_url, true)
    ]);
    var btn = h("button", { type: "button", class: "uc-btn uc-ghost", "aria-expanded": "false", text: "Show the prompt", onclick: function () {
      var open = body.hidden; body.hidden = !open; btn.setAttribute("aria-expanded", String(open)); btn.textContent = open ? "Hide the prompt" : "Show the prompt";
    } });
    return h("article", { class: "uc-agent" }, [
      h("h3", { text: a.name }),
      h("p", { class: "uc-dim", text: a.builtin ? "Built into arbora" : "Served by the " + sys(a.owner).name + " connector" }),
      h("p", { text: a.role_line }),
      btn, body
    ]);
  }

  window.addEventListener("hashchange", route);
  route();
})();
