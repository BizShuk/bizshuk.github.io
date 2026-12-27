# LearnVocab Privacy Policy

Effective December 27, 2026
Last updated December 27, 2026

LearnVocab shows study cards for language, economy, appearance, and coding,
including on the Lock Screen. Spoken playback uses the on-device speech
synthesizer and is not uploaded. Card text and images are requested from an
stts server you configure. The default address is `https://stts.shuks.dev:443`.
The developer does not create a LearnVocab account and does not operate an
advertising or analytics service inside the App.

## 1. Scope

This policy covers the iPhone app, its widgets, and the Mac app: the server
address and API key you enter, the study settings and device ID sent to
request cards, the cards and images that come back, on-device speech, and the
local card history.

## 2. Information the App handles

The App handles the stts address and API key you enter, the subject, level,
and categories you select, a device ID, and the card text and images returned
by that server. The device ID is a random UUID that the App creates the first
time it needs one. It is not an advertising identifier and is not derived from
your hardware or your identity. The API key and the device ID are stored in
the device Keychain. Cards, a history of up to 1000 cards for each subject,
and downloaded images are stored in the App's shared container. Other settings
are stored in local app settings. The App does not request contacts, photos,
camera, microphone, location, health, payment, or an advertising identifier.
Economy cards are study material. The App does not ask for your financial
accounts.

## 3. How information is used

Information is used to request and show the next cards, speak a card on the
device, and keep a local review history. The server uses the device ID to
avoid giving the same device cards it has already received, and to return the
same set when the same request is repeated within one hour. The developer does
not use this information for analytics, advertising, profiling, or sale.

## 4. Sharing and external services

Requests go only to the stts address you set. Until you change it, that
address is `https://stts.shuks.dev:443`, a server operated in connection with
this developer and reached through Cloudflare. To request cards, the App sends
your API key, the device ID, the subject, languages, level or difficulty,
categories, and card count to `GET /v1/learnvocab/items`. To download a card
image, it sends your API key and the device ID to `GET
/v1/learnvocab/items/{id}/picture`, where `{id}` is the card number.

Cards and images are generated before you request them, using AI models. Your
requests are not sent to a model provider. The App does not send the terms of
cards you have seen, and it does not write or send a prompt. If you point the
App at a different address, that operator's practices apply instead, and this
policy does not describe them.

## 5. Storage and retention

The API key and the device ID are stored in the device Keychain. Study
settings are stored in local app settings. Card text, the per-subject history,
and images stay in the App's shared container until you remove the App, which
removes that local data. Keychain items, including the API key and the device
ID, can remain on the device after the App is removed.

On `stts.shuks.dev`, the server records which cards each device ID received:
the device ID, the card number, a fingerprint of the request settings, and the
time. These records are kept for 180 days. A daily job then deletes them, so a
record can remain for up to one more day. A temporary cache keeps the device
ID with its recent results, the card numbers it has received, and its last
request time for each subject. An entry in that cache expires at most 30 days
after it was last used. Deleted records can remain in database backups, for
which this policy does not set a period.

The server also keeps technical records for about 30 days. These contain the
request path, status, and timing, and can contain the network address and the
user agent of the request. They do not contain the API key or the device ID.
Error lines in the host container log contain the path and status, and are
limited by size (at most 3 files of 10 MB) instead of by date. A different
stts address is outside these limits.

## 6. Your privacy choices

You choose the server address, the API key, the subject, and the level. You
can clear the key and the address in Settings, or remove the App. LearnVocab
does not create an account, so there is no LearnVocab account to delete. The
App does not include a control that resets the device ID or deletes records
from the server. Those records expire as described in Storage and retention.
Do not put an API key or private study content in a public support issue.

## 7. Security

Connections use TLS. For `stts.shuks.dev`, the App also trusts one certificate
authority bundled with the App, and it still uses the system trust evaluation
for the host name and the certificate period. It does not accept every
certificate. The API key and the device ID stay in the Keychain and are sent
only to the stts address you set. Do not post the API key in public.

## 8. Children's privacy

LearnVocab is a general-audience study app. It is not in the Kids Category and
it does not create an account for a child. A parent or guardian should decide
whether a child may use it and which server receives study requests.

## 9. Changes to this policy

This policy may change when App features, data practices, or legal obligations
change. The effective date will be revised when a new version is published.

## 10. Contact

Use the [public support issue tracker](https://github.com/bizshuk/bizshuk.github.io/issues)
for privacy and support requests. Never post an API key, a private prompt, or
other credential in a public issue.

Copyright 2026 BizShuk.
