# Custom domain

The site is live at https://geiserx.github.io/OwnDataClub/ until owndata.club points at GitHub Pages.

Every link and asset path in the site is relative, so the same files work under `/OwnDataClub/` and at the root of a domain.

## Steps, once the DNS records resolve

1. Point the apex domain at GitHub Pages with four `A` records (185.199.108.153, 185.199.109.153, 185.199.110.153 and 185.199.111.153) and, if you want IPv6, the four `AAAA` records from the GitHub Pages documentation. Add a `CNAME` record for `www` to `geiserx.github.io`.
2. Add a file named `CNAME` at the root of this repository that holds one line: `owndata.club`. The Pages workflow copies it into the published site.
3. In the repository settings, under Pages, enter `owndata.club` as the custom domain and turn on "Enforce HTTPS" once the certificate is issued.
4. Check that https://owndata.club/options/ and https://owndata.club/about/ answer 200.

The `og:image` tags already use https://owndata.club/assets/brand/og-1200x630.png, so link previews work once the domain is live.
