/* ============================================================
   中文课本 — native A4 paginator
   Reflows the flowing .reader content into discrete A4 .book-page
   boxes that are identical on screen and in print. Because the same
   fixed-size pages are what the browser prints, the page numbers it
   stamps on each page — and the page numbers it writes into the
   Table of Contents — match the printed pages exactly.

   No browser print header/footer is used; every page number and the
   running footer are real DOM elements.
   ============================================================ */
(function () {
  "use strict";

  /* Blocks that must never be split across a page boundary. They are
     placed whole; if one cannot fit on the current page it moves to a
     fresh one. (None in this series is taller than a page.) */
  var ATOMIC = /\b(charcard|readbox|recite|reflect|track|radcorner|recognise|mustknow|saybubble|culture|activity|twopaths|cando|scriptturn|ex-numbers|ex-find|radfam|vtable|tbl-wrap|unit-open|partband|sheet-foot)\b/;

  /* Wrappers we are allowed to descend into and split. These carry no
     CSS counters, so splitting them with shallow clones is safe.
     (.convs / .exercises use CSS counters and stay whole = atomic.) */
  var SPLITTABLE = /\b(lblock|lblock__body|charstudy|takehome)\b/;

  /* Don't leave these stranded as the last thing on a page — pull them
     to the next page with the block that follows. */
  var KEEP_WITH_NEXT = /\b(lblock__head|partband|unit-open|sec-title|toc-title|kicker|radcorner__h|culture__lbl)\b/;

  function cls(node) { return node.nodeType === 1 ? (node.getAttribute("class") || "") : ""; }
  function isAtomic(node) { return node.nodeType !== 1 || ATOMIC.test(cls(node)); }
  function isSplittable(node) {
    if (node.nodeType !== 1) return false;
    if (!SPLITTABLE.test(cls(node))) return false;
    return node.firstElementChild != null;
  }
  function isKeep(node) { return node.nodeType === 1 && KEEP_WITH_NEXT.test(cls(node)); }

  function shallowClone(el) {
    var c = el.cloneNode(false);
    c.removeAttribute && c.removeAttribute("id"); // ids stay unique on the first page only
    return c;
  }

  function run() {
    var reader = document.querySelector(".reader");
    if (!reader || reader.dataset.paginated === "1") return;
    reader.dataset.paginated = "1";

    var bandLabel = bookLabel();

    // Capture the source flow elements in order (cover, sheets, and any
    // stray blocks like an end colophon), then rebuild as pages.
    var srcChildren = Array.prototype.filter.call(
      reader.children, function (el) { return el.nodeType === 1; }
    );
    var cover = reader.querySelector(".cover");

    var pagesRoot = document.createElement("div");
    pagesRoot.className = "book";
    // Attach now so heights are measured against laid-out pages.
    reader.appendChild(pagesRoot);

    // safety valve against any pathological layout loop
    var PAGE_CAP = 600;

    // ---- paginator state ------------------------------------
    var page, content, stack, pageNo = 0, footLabel = "";
    var pageList = [];

    function newPage(opts) {
      opts = opts || {};
      if (pageList.length > PAGE_CAP) throw new Error("paginate: page cap exceeded");
      page = document.createElement("div");
      page.className = "book-page" + (opts.cover ? " book-page--cover" : "");
      content = document.createElement("div");
      content.className = "book-page__content";
      page.appendChild(content);
      pagesRoot.appendChild(page);
      pageList.push(page);

      if (!opts.cover) {
        pageNo += 1;
        page.dataset.page = pageNo;
        var foot = document.createElement("div");
        foot.className = "book-page__foot";
        foot.innerHTML =
          '<span class="bpf-brand">' + bandLabel + "</span>" +
          '<span class="bpf-sec"></span>' +
          '<span class="bpf-no">' + pageNo + "</span>";
        foot.querySelector(".bpf-sec").textContent = footLabel || "";
        page.appendChild(foot);
      }

      // Re-open any wrappers that were mid-split, as fresh shallow clones.
      if (stack && stack.length) {
        var parent = content;
        for (var i = 0; i < stack.length; i++) {
          stack[i].el = shallowClone(stack[i].orig);
          parent.appendChild(stack[i].el);
          parent = stack[i].el;
        }
      } else {
        stack = stack || [];
      }
    }

    function container() { return stack.length ? stack[stack.length - 1].el : content; }
    function fits() { return content.scrollHeight <= content.clientHeight + 1; }

    /* Find every keep-with-next heading stranded at the tail of the current page,
       climbing up through wrapper clones that hold no real content on this page.
       Example: an .lblock whose .lblock__head fits at the bottom but whose body
       starts on the next page — and, one level up, a 拓展/核心 .partband that now
       has nothing after it. All such headings travel together to the next page.

       Read-only: returns an array of {el, level}, deepest first, where level is the
       stack index of the container the heading must re-enter on the next page
       (-1 = the page root). Empty when nothing is stranded or when pulling would
       blank the page (a heading that is the page's only content stays put). */
    function strandedKeeps() {
      var pulls = [];
      var level = stack.length - 1;
      var c = container();
      var skip = null;          // the live (next-level) clone to ignore as a tail
      var hasReal = false;
      while (true) {
        // Collect a run of trailing keep headings at this level (ignoring `skip`).
        var tail = c.lastElementChild;
        while (tail) {
          if (tail === skip) { tail = tail.previousElementSibling; continue; }
          if (tail.nodeType === 1 && isKeep(tail)) {
            pulls.push({ el: tail, level: level });
            tail = tail.previousElementSibling;
          } else break;
        }
        // Does this container still hold real content (not `skip`, not a pulled head)?
        hasReal = false;
        for (var ch = c.firstChild; ch; ch = ch.nextSibling) {
          if (ch === skip) continue;
          if (ch.nodeType === 1 && pulls.some(function (p) { return p.el === ch; })) continue;
          if (ch.nodeType === 1 || (ch.textContent || "").trim().length) { hasReal = true; break; }
        }
        if (hasReal || level < 0) break; // keep real content here, or reached root
        skip = c;                         // this clone is empty -> it moves on too
        level -= 1;
        c = (level >= 0) ? stack[level].el : content;
      }
      // Never strand a blank, already-numbered page: if nothing real remains, the
      // heading(s) are the page's only content — leave them where they are.
      return hasReal ? pulls : [];
    }

    function breakPage() {
      // Pull the trailing keep-with-next heading chain onto the new page so a
      // heading is never the last thing on a page (header on one page, its text on
      // the next).
      var pulls = strandedKeeps();
      pulls.forEach(function (p) { if (p.el.parentNode) p.el.parentNode.removeChild(p.el); });
      newPage();
      // Re-enter each heading at the top of its reopened container; iterating in
      // collection order while inserting at firstChild restores document order.
      pulls.forEach(function (p) {
        var target = (p.level >= 0 && stack[p.level]) ? stack[p.level].el : content;
        target.insertBefore(p.el, target.firstChild);
      });
    }

    function place(node) {
      var c = container();
      c.appendChild(node);
      if (fits()) return;

      // Doesn't fit on the current page.
      c.removeChild(node);

      // A large data table (.tbl-wrap > table) flows row-by-row across pages with
      // its header repeated, so it can start right under its section heading and
      // fill the page instead of jumping whole to the next one.
      if (isTableWrap(node)) { placeTable(node); return; }

      if (isSplittable(node)) {
        var clone = shallowClone(node);
        c.appendChild(clone);
        if (!fits()) { c.removeChild(clone); breakPage(); container().appendChild(clone); }
        stack.push({ orig: node, el: clone });
        var kids = Array.prototype.slice.call(node.childNodes);
        for (var i = 0; i < kids.length; i++) place(kids[i]);
        stack.pop();
        return;
      }

      // Atomic (or empty wrapper / text / paragraph): move to a fresh page.
      breakPage();
      container().appendChild(node);
      // If it still overflows an empty page it is simply taller than a
      // page — accepted as-is (does not happen in this series).
    }

    function isTableWrap(node) {
      return node.nodeType === 1 && /\btbl-wrap\b/.test(cls(node)) &&
             node.querySelector("table") && node.querySelector("tbody > tr");
    }

    /* Split a tall .tbl-wrap so its rows flow across pages. Each page fragment is a
       fresh wrapper + table carrying a cloned <thead>, so every continuation keeps
       the column headers. Called only when the whole table does not fit. */
    function placeTable(srcWrap) {
      var srcTable = srcWrap.querySelector("table");
      var srcThead = srcTable.querySelector("thead");
      var rows = Array.prototype.slice.call(srcTable.querySelectorAll("tbody > tr"));
      var tb;

      /* Short tables never split: a repeated (or stranded) header over a 2–6 row
         table reads as a defect — move the whole wrap to a fresh page instead.
         breakPage() pulls any stranded section heading along with it. */
      if (rows.length <= 6) {
        breakPage();
        container().appendChild(srcWrap);
        return;
      }

      function freshFragment() {
        var w = shallowClone(srcWrap);
        var t = shallowClone(srcTable);
        w.appendChild(t);
        if (srcThead) t.appendChild(srcThead.cloneNode(true));
        var body = document.createElement("tbody");
        t.appendChild(body);
        container().appendChild(w);
        return body;
      }

      tb = freshFragment();
      if (!fits()) {                       // not even the header fits here — new page
        var w0 = tb.parentNode.parentNode; // tbody -> table -> wrap
        w0.parentNode.removeChild(w0);
        breakPage();
        tb = freshFragment();
      }
      for (var i = 0; i < rows.length; i++) {
        tb.appendChild(rows[i]);
        if (!fits()) {
          tb.removeChild(rows[i]);
          if (!tb.firstChild) {            // header-only fragment — never strand it at a page foot
            var w1 = tb.parentNode.parentNode; // tbody -> table -> wrap
            w1.parentNode.removeChild(w1);
          }
          breakPage();
          tb = freshFragment();
          tb.appendChild(rows[i]);         // a single row always fits on a fresh page
        }
      }
    }

    // ---- rebuild every reader child into pages -------------
    srcChildren.forEach(function (el) {
      if (el === cover) {
        newPage({ cover: true });
        content.appendChild(cover);
        return;
      }

      if (el.classList && el.classList.contains("sheet")) {
        // running footer label = the right-hand text of the sheet's foot,
        // else its screen label
        var footEl = el.querySelector(".sheet-foot");
        var lbl = "";
        if (footEl) {
          var spans = footEl.querySelectorAll("span");
          if (spans.length) lbl = spans[spans.length - 1].textContent.trim();
        }
        if (!lbl) lbl = el.getAttribute("data-screen-label") || "";
        footLabel = lbl;

        stack = [];
        newPage();
        var firstPage = page; // anchor target for this section
        if (el.id) firstPage.id = el.id;
        if (el.getAttribute("data-screen-label"))
          firstPage.setAttribute("data-screen-label", el.getAttribute("data-screen-label"));

        var kids = Array.prototype.slice.call(el.childNodes);
        kids.forEach(function (kid) {
          if (kid.nodeType === 1 && kid.classList && kid.classList.contains("sheet-foot")) return;
          place(kid);
        });
        return;
      }

      // Any other stray block (e.g. an end-of-book colophon line):
      // continue the flow onto the current page.
      if (!page) { stack = []; newPage(); }
      place(el);
    });

    // Tidy: remove any empty split-wrapper clones left at page ends. Iterate in
    // reverse document order so an emptied child (e.g. an .lblock__body) is removed
    // before its parent (.lblock) is checked, letting now-empty parents go too.
    var shells = Array.prototype.slice.call(
      pagesRoot.querySelectorAll(".lblock, .lblock__body, .charstudy, .takehome")
    ).reverse();
    shells.forEach(function (el) { if (!el.firstChild) el.parentNode.removeChild(el); });

    // Remove the now-emptied original shells; keep pagesRoot.
    srcChildren.forEach(function (s) {
      if (s !== pagesRoot && s.parentNode === reader && !s.querySelector(".book-page"))
        reader.removeChild(s);
    });

    // ---- fill the Table of Contents now that pages are numbered ----
    buildToc(pagesRoot);
  }

  function bookLabel() {
    // From the cover series line or document title: "中文课本 · 高级 Senior"
    var t = document.title || "";
    var m = t.split("—")[0].trim();
    return m || "中文课本";
  }

  function pageNumberOf(el) {
    var p = el.closest(".book-page");
    return p ? parseInt(p.dataset.page, 10) : null;
  }

  /* Build the Table of Contents from the landmark headings now that
     everything has a page number. The TOC shell is the page that
     contains #toc (authored in the HTML where the old Scope sheet was). */
  function buildToc(pagesRoot) {
    var ol = pagesRoot.querySelector("#toc");
    if (!ol) return;
    ol.innerHTML = "";

    var entries = [];

    // Units: each .unit-open. Preserve ruby markup (use innerHTML).
    Array.prototype.forEach.call(pagesRoot.querySelectorAll(".unit-open"), function (uo) {
      var numEl = uo.querySelector(".unit-no .num");
      var themeEl = uo.querySelector(".theme");
      var themeEnEl = uo.querySelector(".theme-en");
      entries.push({
        kind: "unit",
        no: numEl ? numEl.textContent.trim() : "",
        cn: themeEl ? themeEl.innerHTML.trim() : "",
        en: themeEnEl ? themeEnEl.innerHTML.trim() : "",
        page: pageNumberOf(uo)
      });
    });

    // Front/back matter: .sec-title headings (preserve ruby markup).
    Array.prototype.forEach.call(pagesRoot.querySelectorAll(".sec-title"), function (st) {
      if (ol.contains(st)) return;
      var page = pageNumberOf(st);
      var node = st.cloneNode(true);
      var enSpan = node.querySelector(".en");
      var en = enSpan ? enSpan.innerHTML.trim() : "";
      if (enSpan) enSpan.parentNode.removeChild(enSpan);
      var cn = node.innerHTML.trim();
      entries.push({ kind: "matter", cn: cn, en: en, page: page });
    });

    // Sort by page, keep first occurrence per page-ish; build list in page order
    entries = entries.filter(function (e) { return e.page != null; });
    entries.sort(function (a, b) { return a.page - b.page; });

    entries.forEach(function (e) {
      var li = document.createElement("li");
      li.className = "toc__row" + (e.kind === "unit" ? " toc__row--unit" : " toc__row--matter");
      var left = document.createElement("span");
      left.className = "toc__txt";
      if (e.kind === "unit") {
        left.innerHTML =
          '<span class="toc__no">' + (e.no || "") + "</span>" +
          '<span class="toc__cn">' + e.cn + "</span>" +
          '<span class="toc__en">' + e.en + "</span>";
      } else {
        left.innerHTML =
          '<span class="toc__cn">' + e.cn + "</span>" +
          (e.en ? '<span class="toc__en">' + e.en + "</span>" : "");
      }
      var dots = document.createElement("span");
      dots.className = "toc__dots";
      var pg = document.createElement("span");
      pg.className = "toc__pg";
      pg.textContent = e.page;
      li.appendChild(left);
      li.appendChild(dots);
      li.appendChild(pg);
      ol.appendChild(li);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      // wait a tick so web fonts have a chance to load (height accuracy)
      if (document.fonts && document.fonts.ready) {
        document.fonts.ready.then(run).catch(run);
      } else { run(); }
    });
  } else {
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(run).catch(run);
    } else { run(); }
  }
})();
