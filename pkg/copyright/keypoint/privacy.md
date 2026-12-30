# Keypoint Privacy Policy

Effective December 30, 2026
Last updated December 30, 2026

Keypoint is a Safari web extension for macOS and iPhone that highlights key
points in articles using on-device Apple Intelligence. This policy explains the
information Keypoint handles, where it goes, and the controls available to you.

## 1. Scope

This policy applies to the Keypoint host app and Safari web extension on macOS
26 or later and iOS 26 or later, including article text extraction, on-device
key point analysis, highlight rendering, Safari Translate re-analysis, and
extension popup settings.

## 2. Information the App handles

When Keypoint is enabled for a website you visit in Safari, the extension
handles:

- Main article text extracted in batches from the active web page, plus the
  short quotes returned by the on-device model so highlights can be placed on
  the page.
- Page hostname values used solely to check your per-website enable or disable
  preference.
- Random per-load page identifiers and Safari tab identifiers used strictly in
  memory to route responses and cancel stale analysis work when you reload,
  leave, or translate a page.
- Extension preferences you choose: global on/off state, disabled hostnames,
  per-kind visibility, highlight colors, and whole-paragraph tinting.

The developer does not collect these items. Keypoint does not request contacts,
photos, camera, microphone, location, health, payment, account credentials, or
advertising identifiers, and does not include analytics, crash-reporting, or
advertising SDKs.

## 3. How information is used

Information is handled solely to provide Keypoint's core reading features:
identifying key points in the article you are viewing, drawing highlights
without modifying the page DOM, re-analyzing text after Safari Translate
rewrites a page, and remembering your display preferences. It is not used for
advertising, tracking, profiling, model training, or sale.

## 4. On-device processing and external services

Keypoint sends extracted article text only from the Safari extension content
script through Safari native messaging to the bundled Keypoint extension
handler on your device. Analysis runs locally using Apple's Foundation Models
framework (`SystemLanguageModel`). Keypoint operates no developer backend,
makes no network requests of its own, and sends no web page content to any
third-party AI service.

Apple provides macOS, iOS, Safari, and Apple Intelligence / Foundation Models
under Apple's own platform terms and privacy policies. Websites you visit
continue to operate under their own privacy policies when loaded by Safari.

## 5. Storage, logging, and retention

- Article text and generated highlights are kept only in memory while the page
  is open and are discarded when you leave, reload, or translate the page.
- Extension preferences (global switch, disabled hostnames, highlight kind
  toggles, colors, and paragraph tint) are stored locally in Safari's
  `browser.storage.local` under the key `settings.v2`. No cloud sync is used.
- The native extension writes operational diagnostic logs using Apple's unified
  logging system (`os.Logger`) containing only the batch block count, result
  status and point count or skip/unavailable reason, and elapsed duration. Page
  text, URLs, hostnames, and quotes are not logged.

## 6. Permissions and your privacy choices

Keypoint requests the Safari extension permissions required for its features:

- `storage`: saves your preferences locally on your device.
- `nativeMessaging`: passes article batches to the bundled on-device extension
  handler for Apple Intelligence analysis.
- `activeTab`: reads the active tab's hostname in the popup so you can toggle
  Keypoint for the current website and display reading status.
- Website access (`http://*/*` and `https://*/*`): runs the content script on
  web pages you explicitly allow in Safari Settings.

You can turn Keypoint off globally or for the current website in the Safari
popup, revoke website access or disable the extension in Safari Settings, or
uninstall Keypoint to remove the app and its local extension storage.

## 7. Security

Because Keypoint performs analysis on device and makes no network requests of
its own, article text does not leave your device through Keypoint. Operational
logs exclude page content, and macOS builds run inside App Sandbox. Still, no
software or device environment is completely immune to risk.

## 8. Children's privacy

Keypoint is a general-purpose reading utility and is not directed to children
under 13. The developer does not knowingly collect personal information from
children through an App-operated service.

## 9. Changes to this policy

This policy may be updated when Keypoint features, data practices, or legal
obligations change. The effective and last-updated dates appear at the top of
this policy.

## 10. Contact

For privacy or support questions, use the
[public support issue tracker](https://github.com/bizshuk/bizshuk.github.io/issues).
Do not post private web page content, credentials, cookies, or secrets in a
public issue.

Copyright 2026 BizShuk.
