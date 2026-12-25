"""Static pages: slug -> (title, meta description, inner HTML)."""
EMAIL = "info.generalpedia1@gmail.com"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'

PAGES = {
    "about": ("About GeneralPedia",
              "Who runs GeneralPedia, what we write about, how articles are written and checked, and how to reach us.",
              f"""
<p class="dek">GeneralPedia is a small, independent reference site that answers everyday questions in plain English: how to do common jobs around the home, what a car model offers, how a tax rule works, what a symptom can mean, how to look after a pet, and what a word, film or place is about.</p>
<h2>Who writes it</h2>
<p>The site is run by a small team and articles are published as the GeneralPedia team. We do not use invented author names or stock photos of people. When an article has been written or reviewed by a named expert, their real name and qualifications will be shown on it.</p>
<h2>How articles are written and checked</h2>
<p>AI writing tools have been used to help draft articles. Every article is edited, cut down to what is useful, and checked against primary sources: government and public health agencies, manufacturers, official statistics and the organizations involved. Those sources are listed at the bottom of each article so you can check them yourself.</p>
<p>Health and money articles are general information. They are not a substitute for a doctor, pharmacist, lawyer or financial adviser, and each one says so clearly.</p>
<p>Read the full rules in our <a href="/editorial-guidelines">editorial guidelines</a>.</p>
<h2>Independence</h2>
<p>Companies cannot pay to be included in an article and we do not sell guest posts or links. If the site carries advertising in the future, ads will be clearly separate from the articles, and our <a href="/privacy-policy">privacy policy</a> will be updated first.</p>
<h2>Contact</h2>
<p>Found a mistake or have a question? Email {MAIL}.</p>
"""),
    "contact": ("Contact GeneralPedia",
                "How to contact GeneralPedia about a correction, a question on an article, or a copyright issue.",
                f"""
<p class="dek">The best way to reach us is by email: {MAIL}</p>
<h2>Corrections</h2>
<p>Tell us the page address, what is wrong, and if possible a link to a reliable source that shows the correct information. We check every report and correct confirmed errors.</p>
<h2>Questions about an article</h2>
<p>We are happy to hear what an article did not answer. We cannot give personal medical, legal or financial advice, but good questions often lead to updates.</p>
<h2>Copyright and legal notices</h2>
<p>Send the page address and a description of the material. See our <a href="/terms">terms of use</a>.</p>
<h2>What we do not accept</h2>
<p>We do not publish guest posts, sponsored articles or paid links, so please do not send those offers.</p>
"""),
    "privacy-policy": ("Privacy Policy",
                       "What data GeneralPedia and its hosting provider process when you visit, what cookies are used, and how to contact us.",
                       f"""
<p><em>Last updated: 25 December 2026</em></p>
<p>This policy explains what happens to your data when you use www.generalpedia.com. There are no accounts and no newsletter. The site uses Google Analytics to count visits and Google AdSense to show ads, and both use cookies as described below.</p>
<h2>Hosting and server logs</h2>
<p>The site is hosted by Vercel Inc. When your browser requests a page, Vercel's servers automatically process technical information such as your IP address, browser type, the page requested, the referring page and the time of the request, so the page can be delivered and the service kept secure. We do not use these logs to identify visitors. See the <a href="https://vercel.com/legal/privacy-policy" rel="noopener">Vercel privacy policy</a>.</p>
<h2>Analytics</h2>
<p>We use Google Analytics 4 to see which pages are read, how visitors reach the site and roughly where they are located, so we can see what is useful and what needs fixing. Google Analytics sets cookies and collects information such as pages viewed, time on page, device and browser type, and an approximate location derived from your IP address. We do not send names, email addresses or other directly identifying information to Google Analytics. You can opt out with the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out browser add-on</a>.</p>
<h2>Advertising</h2>
<p>We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visits to this site and/or other sites on the internet.</p>
<p>You may opt out of personalized advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener">Google Ads Settings</a>. You can also opt out of some third-party vendors' use of cookies for personalized advertising at <a href="https://www.aboutads.info/choices/" rel="noopener">www.aboutads.info</a>. To learn more, see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how Google uses information from sites that use its services</a>.</p>
<p>Visitors in the European Economic Area, the UK and Switzerland are asked for consent before personalized ads or analytics cookies are used, through a consent message provided by Google.</p>
<h2>Search</h2>
<p>The search box works inside your browser; what you type is not sent to us.</p>
<h2>Email</h2>
<p>If you email us, we keep your message and address only as long as we need to reply and to keep a record of corrections. We do not add you to a mailing list or share your address.</p>
<h2>Your rights</h2>
<p>Depending on where you live (for example under the GDPR in the EU and UK, or the CCPA in California), you can ask what personal data we hold about you and have it corrected or deleted. In practice this usually means emails you have sent us. Contact {MAIL}.</p>
<h2>Children</h2>
<p>The site is not directed at children under 13 and we do not knowingly collect their data.</p>
<h2>Changes</h2>
<p>When this policy changes, the date at the top changes too.</p>
"""),
    "terms": ("Terms of Use",
              "The terms for using GeneralPedia: general information only, copyright, outside links and how to report a problem.",
              f"""
<p><em>Last updated: 24 December 2026</em></p>
<h2>Using this site</h2>
<p>By using www.generalpedia.com you agree to these terms. If you do not agree, please do not use the site.</p>
<h2>General information only</h2>
<p>Articles are general guides and may not fit your situation. Health articles are not medical advice: speak to a doctor, pharmacist or other qualified professional, and in an emergency contact your local emergency number. Money, tax, insurance and legal articles are not professional advice; rules change and vary by country and state. Calculators give estimates only. We are not liable for loss or harm from relying on the site.</p>
<h2>Copyright</h2>
<p>The text and original graphics on this site belong to GeneralPedia unless stated otherwise. You may quote short passages with a link to the article. Please do not republish whole articles. Product names and trademarks belong to their owners and are used only to identify what is being discussed.</p>
<h2>Outside links</h2>
<p>We link to other websites for sources and further reading. We do not control them and are not responsible for their content.</p>
<h2>Copyright complaints</h2>
<p>If you believe material on this site infringes your copyright, email {MAIL} with the page address, a description of the work and your contact details.</p>
<h2>Changes</h2>
<p>We may update these terms; the date at the top shows the latest version.</p>
"""),
    "editorial-guidelines": ("Editorial Guidelines",
                             "How GeneralPedia chooses topics, uses AI tools, checks facts against official sources, handles health and money topics, and makes corrections.",
                             f"""
<p><em>Last updated: 24 December 2026</em></p>
<h2>What we cover</h2>
<p>Everyday questions people search for: practical how-to jobs, cars, money basics, general health information, food, pets, culture, places and simple calculators. We aim for one clear, accurate article per question rather than many thin ones.</p>
<h2>Use of AI tools</h2>
<p>In December 2026 every article on the site was rewritten, with the help of AI tools, and its facts checked against primary sources, replacing earlier drafts that had been produced largely automatically. AI tools may still help with drafting. We do not publish unedited AI output, and we never use AI to invent quotes, reviews, test results, statistics or authors.</p>
<h2>Sources</h2>
<ul>
<li>Facts are checked against primary sources: government agencies (for example the IRS, CDC, NHS and NIH), manufacturers, official organizations and the people or companies involved.</li>
<li>Sources are listed at the end of each article.</li>
<li>Numbers that change, such as prices, tax figures or release dates, say which year they apply to.</li>
<li>We do not claim to have tested products we have not tested.</li>
</ul>
<h2>Health and money</h2>
<p>Health articles follow public health guidance and explain when to see a professional. Money, tax, insurance and legal articles explain the rules in general terms and point to the official source. Both carry a clear notice that they are not personal advice.</p>
<h2>Bylines</h2>
<p>Articles are published as the GeneralPedia team. We do not use made-up names or stock photos to suggest an author who does not exist.</p>
<h2>Corrections and updates</h2>
<p>Report errors to {MAIL}. Confirmed errors are corrected and the article's updated date changes. Articles that are no longer accurate or useful are updated, merged or removed.</p>
<h2>Independence</h2>
<p>We do not accept payment for coverage, guest posts or links.</p>
"""),
}
