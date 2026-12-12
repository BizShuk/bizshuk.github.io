#!/usr/bin/env node
/* scripts/check-links.mjs - Zero-dependency local link and image checker for static HTML, gallery.json, and Markdown */

import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const SKIP_DIRS = new Set(['.git', '.agents', '.claude', '.grok', 'node_modules']);
const SKIP_SCHEME_RE = /^(?:https?:|mailto:|tel:|data:|javascript:|blob:|about:|#|$)/i;
const PLACEHOLDER_RE = /\$\{|\{\{|<%|%>|\bundefined\b/;

function walk(dir, results = []) {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
        if (SKIP_DIRS.has(entry.name)) continue;
        const full = path.join(dir, entry.name);
        if (entry.isDirectory()) {
            walk(full, results);
        } else if (entry.isFile()) {
            results.push(full);
        }
    }
    return results;
}

function stripNonHtmlCode(html) {
    // Preserve newlines so line numbers stay accurate.
    return html
        .replace(/<!--[\s\S]*?-->/g, (m) => m.replace(/[^\n]/g, ' '))
        .replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, (m) => m.replace(/[^\n]/g, ' '))
        .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, (m) => m.replace(/[^\n]/g, ' '));
}

function stripMarkdownFences(md) {
    let inFence = false;
    return md
        .split('\n')
        .map((line) => {
            if (/^\s*```/.test(line)) {
                inFence = !inFence;
                return '';
            }
            return inFence ? '' : line;
        })
        .join('\n');
}

function lineNumberAt(text, index) {
    let line = 1;
    for (let i = 0; i < index; i++) {
        if (text.charCodeAt(i) === 10) line++;
    }
    return line;
}

function resolveTarget(filePath, rawRef, baseDir = path.dirname(filePath)) {
    const trimmed = rawRef.trim();
    if (SKIP_SCHEME_RE.test(trimmed) || PLACEHOLDER_RE.test(trimmed)) return null;
    if (trimmed.startsWith('//')) return null;

    const clean = trimmed.split('#')[0].split('?')[0];
    if (!clean) return null;

    let decoded = clean;
    try {
        decoded = decodeURIComponent(clean);
    } catch {
        // Keep raw value if malformed percent-encoding.
    }

    return clean.startsWith('/')
        ? path.join(ROOT, decoded.slice(1))
        : path.resolve(baseDir, decoded);
}

function checkExists(targetPath) {
    return fs.existsSync(targetPath);
}

function scanHtml(filePath) {
    const raw = fs.readFileSync(filePath, 'utf8');
    const clean = stripNonHtmlCode(raw);
    const issues = [];

    const attrRe = /\b(href|src)\s*=\s*(?:"([^"]*)"|'([^']*)')/gi;
    for (const match of clean.matchAll(attrRe)) {
        const ref = match[2] ?? match[3] ?? '';
        const resolved = resolveTarget(filePath, ref);
        if (resolved && !checkExists(resolved)) {
            issues.push({
                file: path.relative(ROOT, filePath),
                line: lineNumberAt(clean, match.index),
                kind: match[1].toLowerCase(),
                ref,
            });
        }
    }

    const ogImgRe = /<meta\b[^>]*property\s*=\s*["']og:image["'][^>]*content\s*=\s*["']([^"']*)["'][^>]*>/gi;
    for (const match of clean.matchAll(ogImgRe)) {
        const ref = match[1] ?? '';
        const resolved = resolveTarget(filePath, ref);
        if (resolved && !checkExists(resolved)) {
            issues.push({
                file: path.relative(ROOT, filePath),
                line: lineNumberAt(clean, match.index),
                kind: 'og:image',
                ref,
            });
        }
    }

    return issues;
}

function scanGalleryJson(filePath) {
    const issues = [];
    const data = JSON.parse(fs.readFileSync(filePath, 'utf8'));
    if (!Array.isArray(data)) return issues;

    data.forEach((item, idx) => {
        for (const key of ['img', 'image', 'link']) {
            const ref = item?.[key];
            if (typeof ref !== 'string' || !ref.trim()) continue;
            // data/gallery.json paths are consumed by root index.html.
            const resolved = resolveTarget(filePath, ref, ROOT);
            if (resolved && !checkExists(resolved)) {
                issues.push({
                    file: path.relative(ROOT, filePath),
                    line: idx + 1,
                    kind: `gallery[${idx}].${key}`,
                    ref,
                });
            }
        }
    });

    return issues;
}

function scanMarkdown(filePath) {
    const raw = fs.readFileSync(filePath, 'utf8');
    const clean = stripMarkdownFences(raw);
    const issues = [];

    const mdLinkRe = /!?\[[^\]]*\]\(\s*([^)\s]+)(?:\s+"[^"]*")?\s*\)/g;
    for (const match of clean.matchAll(mdLinkRe)) {
        const ref = match[1] ?? '';
        const resolved = resolveTarget(filePath, ref);
        if (resolved && !checkExists(resolved)) {
            issues.push({
                file: path.relative(ROOT, filePath),
                line: lineNumberAt(clean, match.index),
                kind: 'md-link',
                ref,
            });
        }
    }

    return issues;
}

function main() {
    const files = walk(ROOT);
    const issues = [];
    let checkedFiles = 0;

    for (const file of files) {
        const rel = path.relative(ROOT, file);
        if (file.endsWith('.html')) {
            checkedFiles++;
            issues.push(...scanHtml(file));
        } else if (rel === path.join('data', 'gallery.json')) {
            checkedFiles++;
            issues.push(...scanGalleryJson(file));
        } else if (file.endsWith('.md') && (rel === 'README.md' || rel.startsWith(`pkg${path.sep}`))) {
            checkedFiles++;
            issues.push(...scanMarkdown(file));
        }
    }

    if (issues.length > 0) {
        for (const issue of issues) {
            console.error(`${issue.file}:${issue.line} [${issue.kind}] broken reference: ${issue.ref}`);
        }
        console.error(`\nFound ${issues.length} broken reference(s) across ${checkedFiles} file(s).`);
        process.exit(1);
    }

    console.log(`OK: checked ${checkedFiles} file(s), 0 broken local links or images.`);
}

main();
