# Prit Dhanani · Portfolio

Personal portfolio. Plain HTML, CSS and JS, no build step.

Live at https://portfolioprit.vercel.app/ (deployed on Vercel).

- `index.html` the site, with the portrait photo embedded in it
- `Prit_Dhanani_CV.pdf` the CV behind the "Download CV" button

## Visitor notifications

When someone opens the live site, the page emails Prit "Someone opened your portfolio" through Web3Forms.
The email carries the page path, referrer origin, browser language, timezone, pointer type and screen size, plus the visitor's local time and UTC time.
No cookies, no IP address, no user agent string.

- The ping runs only on the production host `portfolioprit.vercel.app`, so local files, dev servers and Vercel preview deploys stay quiet.
- Each browser tab pings at most once per day, tracked in `sessionStorage`.
- The Web3Forms access key sits in the public HTML by design, since the service is built for client-side forms. If it ever gets abused, rotate the key in the Web3Forms dashboard and update it in `index.html`.
- The Web3Forms free tier has a monthly email cap, so check the dashboard if pings stop arriving.
- Privacy note: referrer, language and screen size count as online identifiers under GDPR, so the site privacy policy should mention this ping and Web3Forms as the recipient.
