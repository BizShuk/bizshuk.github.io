/* assets/js/textarea-tab.js - indent/unindent 4 spaces on Tab/Shift+Tab inside textarea */
document.addEventListener("keydown", function (e) {
  if (
    e.defaultPrevented ||
    e.key !== "Tab" ||
    e.ctrlKey ||
    e.metaKey ||
    e.altKey ||
    e.isComposing
  ) {
    return;
  }

  var el = e.target;
  if (!el || el.tagName !== "TEXTAREA" || el.readOnly || el.disabled) {
    return;
  }

  e.preventDefault();
  var val = el.value;
  var start = el.selectionStart;
  var end = el.selectionEnd;

  if (!e.shiftKey) {
    if (typeof el.setRangeText === "function") {
      el.setRangeText("    ", start, end, "end");
    } else {
      el.value = val.slice(0, start) + "    " + val.slice(end);
      el.selectionStart = el.selectionEnd = start + 4;
    }
    el.dispatchEvent(new Event("input", { bubbles: true }));
    return;
  }

  var lineStart = val.lastIndexOf("\n", start - 1) + 1;
  var blockEnd = end > start && val.charAt(end - 1) === "\n" ? end - 1 : end;
  var nextNl = val.indexOf("\n", blockEnd);
  var lineEnd = nextNl === -1 ? val.length : nextNl;

  var lines = val.slice(lineStart, lineEnd).split("\n");
  var firstRemoved = 0;
  var totalRemoved = 0;
  var updated = lines.map(function (line, i) {
    var m = line.match(/^ {1,4}/);
    var removed = m ? m[0].length : 0;
    if (i === 0) firstRemoved = removed;
    totalRemoved += removed;
    return removed ? line.slice(removed) : line;
  });

  if (totalRemoved === 0) return;

  var replacement = updated.join("\n");
  if (typeof el.setRangeText === "function") {
    el.setRangeText(replacement, lineStart, lineEnd, "preserve");
  } else {
    el.value = val.slice(0, lineStart) + replacement + val.slice(lineEnd);
  }
  el.selectionStart = Math.max(lineStart, start - firstRemoved);
  el.selectionEnd = Math.max(el.selectionStart, end - totalRemoved);
  el.dispatchEvent(new Event("input", { bubbles: true }));
});
