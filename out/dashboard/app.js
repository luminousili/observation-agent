// Dashboard: renders window.OA (computed by oa/metrics.py) and window.OA_MSGS (raw cited files).
// No numbers are computed here except sums for display of the same values in another place.
(function () {
  "use strict";
  var D = window.OA, M = window.OA_MSGS, app = document.getElementById("app");
  var byId = {};
  D.ranked.concat(D.unranked).forEach(function (p) { byId[p.id] = p; });

  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function usd(n) { return "$" + Math.round(n).toLocaleString("en-US"); }
  function fmt(n) { return Number(n).toLocaleString("en-US"); }
  function one(s) { return String(s).replace(/\s+/g, " ").trim(); }
  function link(href, text) { return '<a href="' + esc(href) + '">' + text + "</a>"; }
  function msgLink(ei) { var e = D.evidence[ei]; return "#/m/" + e.msg + "/" + ei; }
  var CAT = { change_request: "Change request", data_reconciliation: "Reconciliation", recurring_report: "Recurring report",
    approval: "Approval", scheduling: "Scheduling", contract_admin: "Contract admin", system_access: "System access",
    follow_up: "Follow-up", notice_distribution: "Notice distribution" };

  var total = D.ranked.reduce(function (a, p) { return a + p.usd_per_month; }, 0);
  var hours = D.ranked.reduce(function (a, p) { return a + p.hours_per_month; }, 0);
  var run = D.run, c = run.corpus;

  function evItem(ei, showProc) {
    var e = D.evidence[ei], m = M[e.msg];
    return '<div class="ev"><div class="quote">' + esc(one(e.quote)) + "</div>" +
      '<div class="meta">' + esc(m.date || "no date") + " &middot; " + esc(m.from) + " &middot; " +
      link(msgLink(ei), "<code>" + esc(m.path) + "</code>") +
      (e.stall ? '<span class="stall">STALL SIGNAL</span>' : "") +
      (showProc ? " &middot; " + esc(e.label) : "") + "</div></div>";
  }

  function overview() {
    var max = D.ranked.length ? D.ranked[0].usd_per_month : 1;
    var h = "<h1>Where the time goes</h1>" +
      '<p class="lede">Every one of the ' + fmt(c.files_read) + " archived emails was read. " +
      "Recurring work was identified from verbatim quotes, each checked against the raw file before it could count. " +
      "Values use a blended rate of " + usd(D.rate_usd) + " per hour.</p>" +
      '<div class="kpis">' +
      '<div class="kpi"><div class="label">Monthly value</div><div class="value">' + link("#/ranked", usd(total)) +
      '</div><div class="sub">across ' + link("#/ranked", D.ranked.length + " ranked opportunities") + "</div></div>" +
      '<div class="kpi"><div class="label">Hours per month</div><div class="value">' + link("#/ranked", hours.toFixed(1)) +
      '</div><div class="sub">of manual handling an automation could remove</div></div>' +
      '<div class="kpi"><div class="label">Verified quotes</div><div class="value">' + link("#/evidence", fmt(D.evidence.length)) +
      '</div><div class="sub">' + link("#/method", fmt(run.claims_dropped) + " model claims rejected") + "</div></div>" +
      '<div class="kpi"><div class="label">Emails read</div><div class="value">' + link("#/method", fmt(c.files_read)) +
      '</div><div class="sub">' + link("#/method", fmt(c.unique_messages) + " unique, " + c.duplicate_files + " duplicates") + "</div></div></div>" +
      '<h2 id="ranked">Ranked opportunities</h2><table><thead><tr><th>#</th><th>Opportunity</th><th>Work type</th>' +
      '<th class="r">Messages</th><th class="r">Per month</th><th class="r">Hours / mo</th><th class="r">$ / mo</th>' +
      '<th class="r">Running total</th><th>Draft</th></tr></thead><tbody>';
    D.ranked.forEach(function (p) {
      var a = D.artifacts[p.id];
      h += "<tr><td class='num'>" + p.rank + "</td><td>" + link("#/p/" + p.id, esc(p.name)) +
        '<div class="bar"><span style="width:' + (100 * p.usd_per_month / max).toFixed(1) + '%"></span></div></td>' +
        '<td><span class="tag">' + esc(CAT[p.category] || p.category) + "</span></td>" +
        '<td class="r">' + link("#/p/" + p.id + "/all", p.touches) + "</td>" +
        '<td class="r">' + link("#/p/" + p.id + "/formula", p.rate_per_month.toFixed(2)) + "</td>" +
        '<td class="r">' + link("#/p/" + p.id + "/formula", p.hours_per_month.toFixed(1)) + "</td>" +
        '<td class="r"><b>' + link("#/p/" + p.id + "/formula", usd(p.usd_per_month)) + "</b></td>" +
        '<td class="r">' + link("#/p/" + p.id + "/formula", usd(p.running_usd)) + "</td>" +
        "<td>" + (a ? link("#/a/" + p.id, esc(a.kind.toUpperCase())) : '<span class="muted small">below threshold</span>') + "</td></tr>";
    });
    h += "</tbody></table><p class=\"note\">Per month = messages with dated evidence divided by the months the process spans. " +
      "Hours = per month &times; minutes per touch &times; automatable share &divide; 60. Click any figure for its derivation and sources. " +
      "Drafts are produced for opportunities at or above " + usd(D.thresholds.artifact_min_usd) + "/month (top " +
      D.thresholds.artifact_max + " at most).</p>";
    if (D.unranked.length) {
      h += "<h2>Seen but not ranked</h2><p class='lede small'>Recurring-looking work with too little evidence to estimate a monthly rate (needs at least " +
        D.thresholds.min_touches + " messages over " + D.thresholds.min_active_months + " calendar months).</p><table><tbody>";
      D.unranked.forEach(function (p) {
        h += "<tr><td>" + link("#/p/" + p.id, esc(p.name)) + '</td><td class="r">' + link("#/p/" + p.id + "/all", p.touches + " messages") +
          '</td><td class="muted small">' + esc(p.why_unranked) + "</td></tr>";
      });
      h += "</tbody></table>";
    }
    return h;
  }

  function processView(p, sub, arg) {
    var ass = D.assumptions[p.category], a = D.artifacts[p.id];
    var h = '<p class="crumb">' + link("#/", "Opportunities") + " / " + (p.rank ? "#" + p.rank : "not ranked") + "</p>" +
      "<h1>" + esc(p.name) + "</h1><p class='lede'>" + esc(p.description) + "</p>" +
      '<div class="cols"><div>';
    var list, title;
    if (sub === "stall") { list = p.stall_evidence; title = "Quotes that show waiting, chasing or rework"; }
    else if (sub === "from") { list = p.evidence.filter(function (i) { return M[D.evidence[i].msg].from === arg; }); title = "Evidence from " + arg; }
    else if (sub === "month") { list = p.evidence.filter(function (i) { var m = M[D.evidence[i].msg]; return m.date_status === "ok" && monthOf(m) === arg; }); title = "Evidence dated " + arg; }
    else { list = p.evidence; title = "All evidence (" + p.evidence.length + " quotes in " + p.touches + " messages)"; }
    if (sub === "gaps") {
      h += "<h2>Reply gaps in these threads</h2><p class='small muted'>Time between consecutive messages from different senders in the same subject thread, longest first (top 12 of " +
        p.reply_gap_count + ").</p><table><thead><tr><th class='r'>Hours</th><th>Earlier message</th><th>Reply</th></tr></thead><tbody>";
      p.reply_gaps.forEach(function (g) {
        h += "<tr><td class='r'>" + g[0] + "</td><td>" + link("#/m/" + g[1], esc(M[g[1]].subject || "(no subject)")) + "<div class='small muted'>" + esc(M[g[1]].date) +
          "</div></td><td>" + link("#/m/" + g[2], esc(M[g[2]].from)) + "<div class='small muted'>" + esc(M[g[2]].date) + "</div></td></tr>";
      });
      h += "</tbody></table>";
    } else {
      h += "<h2>" + esc(title) + "</h2>" + list.map(function (i) { return evItem(i); }).join("");
    }
    h += "</div><aside>";
    if (p.rank) {
      var all = "#/p/" + p.id + "/all";  // every figure below comes from these messages
      h += '<div class="panel" id="formula"><h3>How the estimate is built</h3><div class="formula num">' +
        link("#/p/" + p.id + "/all", "<b>" + p.touches_dated + "</b> dated messages") + '<span class="op">&divide;</span>' +
        link(all, "<b>" + p.span_months + "</b> months (" + esc(p.first) + " to " + esc(p.last) + ")") + "<br>" +
        '<span class="op">=</span>' + link(all, "<b>" + p.rate_per_month.toFixed(2) + "</b> per month") + "<br>" +
        '<span class="op">&times;</span>' + link("#/method", "<b>" + p.minutes_per_touch + "</b> min per touch") +
        '<span class="op">&times;</span>' + link("#/method", "<b>" + p.automatable_share + "</b> automatable") + '<span class="op">&divide;</span>60<br>' +
        '<span class="op">=</span>' + link(all, "<b>" + p.hours_per_month.toFixed(1) + "</b> hours per month") + "<br>" +
        '<span class="op">&times;</span>' + link("#/method", usd(D.rate_usd) + "/h") + ' <span class="op">=</span>' + link(all, "<b>" + usd(p.usd_per_month) + "</b> per month") + "</div>" +
        '<p class="note">Minutes and share are assumptions for "' + esc(CAT[p.category]) + '" work: ' + esc(ass.basis) +
        (p.undated ? " " + p.undated + " undated message(s) count as evidence but not in the rate." : "") + "</p></div>";
    } else {
      h += '<div class="panel"><h3>Not ranked</h3><p class="small">' + esc(p.why_unranked) + "</p></div>";
    }
    h += '<div class="panel"><h3>What to automate</h3><p class="small">' + esc(p.automation) + "</p>" +
      (a ? "<p class='small'>" + link("#/a/" + p.id, "Open drafted " + esc(a.kind.toUpperCase()) + ": " + esc(a.title)) + "</p>" : "") + "</div>";
    h += '<div class="panel"><h3>Who sends it</h3><table class="small"><tbody>' + p.people.map(function (x) {
      return "<tr><td>" + esc(x[0]) + '</td><td class="r">' + link("#/p/" + p.id + "/from/" + encodeURIComponent(x[0]), x[1]) + "</td></tr>";
    }).join("") + "</tbody></table></div>";
    h += '<div class="panel"><h3>Where it stalls</h3><p class="small">' +
      link("#/p/" + p.id + "/stall", "<b>" + p.stall_evidence.length + "</b> quotes") + " show waiting, chasing or rework.<br>" +
      link("#/p/" + p.id + "/gaps", "<b>" + p.reply_gap_count + "</b> reply gaps") + " in these threads" +
      (p.reply_gap_median_h != null ? ", median <b>" + p.reply_gap_median_h + " h</b>, " + link("#/p/" + p.id + "/gaps", "<b>" + p.slow_replies + "</b>") +
        " over " + D.thresholds.slow_reply_hours + " h." : ".") + "</p></div>";
    h += '<div class="panel"><h3>Active months</h3><p class="small">' + p.active_months.map(function (mo) {
      return link("#/p/" + p.id + "/month/" + mo, mo); }).join(", ") + "</p></div>";
    return h + "</aside></div>";
  }

  function monthOf(m) {
    var d = new Date(m.date);
    if (isNaN(d)) return "";
    return d.getUTCFullYear() + "-" + String(d.getUTCMonth() + 1).padStart(2, "0");
  }

  function messageView(mid, ei) {
    var m = M[mid];
    if (!m) return "<h1>Message not found</h1>";
    var spans = [];
    D.evidence.forEach(function (e, i) { if (e.msg === mid) spans.push([e.start, e.end, i]); });
    spans.sort(function (a, b) { return a[0] - b[0]; });
    var out = "", pos = 0;
    spans.forEach(function (s) {
      if (s[0] < pos) return;
      out += esc(m.raw.slice(pos, s[0])) + '<mark id="e' + s[2] + '" title="' + esc(D.evidence[s[2]].label) + '">' +
        esc(m.raw.slice(s[0], s[1])) + "</mark>";
      pos = s[1];
    });
    out += esc(m.raw.slice(pos));
    var procs = {};
    spans.forEach(function (s) {
      D.ranked.concat(D.unranked).forEach(function (p) { if (p.evidence.indexOf(s[2]) >= 0) procs[p.id] = p; });
    });
    var h = '<p class="crumb">' + link("javascript:history.back()", "Back") + "</p><h1>" + esc(m.subject || "(no subject)") + "</h1>" +
      '<dl class="hdr"><dt>File</dt><dd><code>' + esc(m.path) + "</code></dd>" +
      (m.dups.length ? "<dt>Same message</dt><dd><code>" + m.dups.map(esc).join("</code>, <code>") + "</code> (duplicate files, identical content)</dd>" : "") +
      "<dt>From</dt><dd>" + esc(m.from) + "</dd><dt>To</dt><dd>" + esc(m.to.length > 300 ? m.to.slice(0, 300) + " ..." : m.to) + "</dd>" +
      "<dt>Date</dt><dd>" + esc(m.date || "none") + (m.date_status !== "ok" ? ' <span class="stall">' + esc(m.date_status.replace(/_/g, " ")) + "</span>" : "") + "</dd>" +
      "<dt>Cited in</dt><dd>" + (Object.keys(procs).map(function (k) { return link("#/p/" + k, esc(procs[k].name)); }).join(", ") || "reply-gap timing only") + "</dd></dl>" +
      '<p class="small muted">Raw file as stored. Highlighted: the exact text each cited quote matched (' + spans.length + ").</p>" +
      '<pre class="raw">' + out + "</pre>";
    setTimeout(function () { var el = document.getElementById("e" + (ei != null ? ei : (spans[0] || [])[2])); if (el) el.scrollIntoView({ block: "center" }); }, 0);
    return h;
  }

  function md(text, ev) {
    var lines = esc(text).split("\n"), h = "", list = null;
    function inline(s) {
      return s.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/`([^`]+)`/g, "<code>$1</code>")
        .replace(/\[E(\d+)\]/g, function (all, n) { var i = ev[n - 1]; return i == null ? all : link(msgLink(i), "[E" + n + "]"); });
    }
    function close() { if (list) { h += "</" + list + ">"; list = null; } }
    lines.forEach(function (l) {
      var t = l.trim(), m;
      if (!t) { close(); return; }
      if ((m = t.match(/^(#{1,4})\s+(.*)$/))) { close(); var lv = Math.min(4, m[1].length + 1); h += "<h" + lv + ">" + inline(m[2]) + "</h" + lv + ">"; }
      else if ((m = t.match(/^[-*]\s+(?:\[[ x]\]\s+)?(.*)$/))) { if (list !== "ul") { close(); h += "<ul>"; list = "ul"; } h += "<li>" + inline(m[1]) + "</li>"; }
      else if ((m = t.match(/^\d+[.)]\s+(.*)$/))) { if (list !== "ol") { close(); h += "<ol>"; list = "ol"; } h += "<li>" + inline(m[1]) + "</li>"; }
      else { close(); h += "<p>" + inline(t) + "</p>"; }
    });
    close();
    return h;
  }

  function artifactView(pid) {
    var a = D.artifacts[pid], p = byId[pid];
    if (!a) return "<h1>No draft</h1>";
    var h = '<p class="crumb">' + link("#/", "Opportunities") + " / " + link("#/p/" + pid, esc(p.name)) + ' / draft</p><div class="doc">' +
      '<p><span class="pill">' + esc(a.kind.toUpperCase()) + "</span> <span class='small muted'>Drafted by a model from the cited quotes only; review before use. " +
      link(a.file, "Markdown file") + "</span></p><h1>" + esc(a.title) + "</h1>" + md(a.body, a.evidence) + "<h2>Sources</h2>" +
      a.evidence.map(function (i, n) { return "<p class='small'><b>[E" + (n + 1) + "]</b></p>" + evItem(i); }).join("") + "</div>";
    return h;
  }

  function evidenceView() {
    var h = "<h1>All verified evidence</h1><p class='lede'>" + fmt(D.evidence.length) +
      " quotes, each an exact match (whitespace-normalized) inside the cited raw file. Grouped by process.</p>";
    D.ranked.concat(D.unranked).forEach(function (p) {
      h += "<h2>" + link("#/p/" + p.id, esc(p.name)) + " <span class='small muted'>" + p.evidence.length + "</span></h2>" +
        p.evidence.slice(0, 5).map(function (i) { return evItem(i); }).join("") +
        (p.evidence.length > 5 ? "<p class='small'>" + link("#/p/" + p.id + "/all", "All " + p.evidence.length + " quotes") + "</p>" : "");
    });
    return h;
  }

  function methodView() {
    var dr = run.drop_reasons || {};
    var h = "<h1>Method and coverage</h1><p class='lede'>Parsing, de-duplication, citation checking and every number on this dashboard are computed by code. " +
      "Models read the mail in batches, proposed quotes and process labels, named the groups and drafted the documents.</p>" +
      "<h2>Coverage</h2><table><tbody>" +
      row("Files read", link("files-read.tsv", fmt(c.files_read)) + " (" + fmt(c.bytes_read) + " characters)") +
      row("Unique messages", fmt(c.unique_messages)) +
      row("Duplicate files", c.duplicate_files + " (same normalized content; citations point to the first file, duplicates listed on each message)") +
      row("Dates missing / unparseable / out of range", c.date_missing + " / " + c.date_unparseable + " / " + c.date_out_of_range + " (kept as evidence, left out of rates and reply gaps)") +
      row("Batches sent to readers", c.chunks + (run.failed_chunks.length ? " (" + run.failed_chunks.length + " failed)" : " (none failed)")) +
      row("Largest message", "<code>" + esc(c.largest_file) + "</code>, " + fmt(c.largest_bytes) + " characters, read in " + c.largest_chunks + " batches") +
      "</tbody></table><h2>Citation check</h2><table><tbody>" +
      row("Claims proposed by readers", fmt(run.claims_total)) + row("Kept (quote found in the cited file)", fmt(run.claims_kept)) +
      Object.keys(dr).map(function (k) { return row("Dropped: " + k.replace(/_/g, " "), link("dropped-claims.jsonl", fmt(dr[k]))); }).join("") +
      "</tbody></table><h2>Assumptions per work type</h2><table><thead><tr><th>Work type</th><th class='r'>Minutes per touch</th><th class='r'>Automatable share</th><th>Basis</th></tr></thead><tbody>" +
      Object.keys(D.assumptions).map(function (k) { var x = D.assumptions[k];
        return "<tr><td>" + esc(CAT[k]) + "</td><td class='r'>" + x.minutes + "</td><td class='r'>" + x.share + "</td><td class='small'>" + esc(x.basis) + "</td></tr>"; }).join("") +
      "</tbody></table><h2>Run</h2><table><tbody>" +
      row("Run", esc(run.stamp) + ", " + run.seconds + " s") +
      row("Model calls this run / served from cache", run.model_calls + " / " + run.cache_hits) +
      row("Models", "read: " + esc(run.models.map) + ", group: " + esc(run.models.cluster) + ", draft: " + esc(run.models.draft) + " (Claude Code subscription, no API key)") +
      row("Process labels", run.cluster.distinct_labels + " distinct, " + run.cluster.unassigned_labels + " not grouped into a process") +
      "</tbody></table>";
    return h;
    function row(k, v) { return "<tr><td class='muted'>" + esc(k) + "</td><td>" + v + "</td></tr>"; }
  }

  function route() {
    var parts = (location.hash || "#/").slice(2).split("/").map(decodeURIComponent);
    var h;
    if (parts[0] === "p" && byId[parts[1]]) h = processView(byId[parts[1]], parts[2], parts[3]);
    else if (parts[0] === "m") h = messageView(parts[1], parts[2] != null && parts[2] !== "" ? +parts[2] : null);
    else if (parts[0] === "a") h = artifactView(parts[1]);
    else if (parts[0] === "evidence") h = evidenceView();
    else if (parts[0] === "method") h = methodView();
    else h = overview();
    app.innerHTML = h;
    if (parts[0] === "ranked") { var t = document.getElementById("ranked"); if (t) t.scrollIntoView(); }
    else if (parts[0] === "p" && parts[2] === "formula") { var f = document.getElementById("formula"); if (f) f.scrollIntoView({ block: "center" }); }
    else if (parts[0] !== "m") window.scrollTo(0, 0);
  }
  document.getElementById("foot").textContent = "Run " + run.stamp + " · " + fmt(c.files_read) + " files read · " +
    run.claims_kept + " verified quotes · figures computed by code from cited messages; minutes per task are stated assumptions.";
  window.addEventListener("hashchange", route);
  route();
})();
