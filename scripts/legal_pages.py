"""Contact and Privacy & accessibility pages (footer pages)."""
from html import escape as e


def build(b):
    SITE = b.SITE
    mail = e(SITE['contact'])
    L = lambda p: b.link('contact.html', p)
    contact = f'''<article class="info-page"><header class="info-hero"><span class="eyebrow">Contact</span><h1>Say hello</h1><p>Questions about a lesson, something that isn’t working, or an idea for a new activity? I’d love to hear from you.</p></header>
<div class="info-grid"><section class="info-card"><h2>Email Mr. Polsky</h2><p>Students, parents and teachers are all welcome to write. I read every message and will reply as soon as I can.</p><a class="primary" href="mailto:{mail}">Email {mail}</a></section>
<section class="info-card"><h2>Students</h2><p>Class assignments and due dates are in Google Classroom. If a page or interactive on this site isn’t working, tell me which page it was and what device you were using.</p></section>
<section class="info-card"><h2>Parents and teachers</h2><p>Looking for ways to help at home or use the lessons in a classroom? Start with <a href="{L("grown-ups.html")}">For parents and teachers</a> or the <a href="{L("research/index.html")}">research tools</a>.</p></section>
<section class="info-card"><h2>Find me online</h2><p>More about me, plus my social links, are on the <a href="{L("about.html")}">About page</a>.</p></section></div></article>'''
    b.page('contact.html', 'Contact Mr. Polsky', 'Contact Mr. Polsky about the Grade 5 lessons: questions, ideas, or help with a page that is not working.', contact, 'about')
    privacy = f'''<article class="info-page"><header class="info-hero"><span class="eyebrow">Privacy &amp; accessibility</span><h1>Your privacy and a site for everyone</h1><p>This is a free site for students, families and teachers. Here is what it does and does not do with information, and how it is built to work for everyone.</p></header>
<div class="info-stack"><section class="info-card" id="privacy"><h2>Privacy</h2>
<h3>What this site does not collect</h3><p>You don’t need an account or a password. The site has no sign-up forms. Names, answers and anything you type into a lesson or game stay on your own device and are never sent to me.</p>
<h3>Visit statistics</h3><p>I use Google Analytics to count visits and see which lessons are used, so I can make them better. It records things like the page visited, the type of device and the general area of the visit. I have turned off Google’s advertising features in Analytics. Student answers and form entries are never sent to it.</p>
<h3>Advertising</h3><p>Ads from Google AdSense help pay for the site and keep it free. Google and its partners may use cookies or similar tools to show and measure ads. Visitors can manage ad settings at <a href="https://adssettings.google.com" target="_blank" rel="noopener">Google Ad Settings</a> or through their browser’s cookie settings.</p>
<h3>Videos and other websites</h3><p>Lesson videos play from YouTube using its privacy-enhanced mode. Some lessons link to other websites. Those sites have their own privacy rules, and I can’t control them.</p>
<h3>Children</h3><p>Grown-ups: this site is meant to be safe for children to use on their own. It does not ask children for personal information. Please talk with children about staying safe online, and never share a full name, address or school information on the web.</p>
<h3>Questions</h3><p>Email <a href="mailto:{mail}">{mail}</a> and I’ll help.</p></section>
<section class="info-card" id="accessibility"><h2>Accessibility</h2><p>I want every student to be able to use this site. It is built to work with:</p><ul><li>Keyboards: you can reach every link and button without a mouse.</li><li>Screen readers: pages use headings, labels and descriptions for images.</li><li>Phones, tablets and computers: pages resize to fit the screen.</li><li>Light and dark modes, and larger text through your browser’s zoom.</li><li>Reduced motion: animations calm down if your device asks for that.</li></ul><p>If something is hard to use, please tell me. Email <a href="mailto:{mail}">{mail}</a> with the page and what went wrong, and I’ll work on a fix.</p></section>
<section class="info-card"><h2>Related</h2><p><a href="{L("about.html")}">About me</a> · <a href="{L("contact.html")}">Contact</a> · <a href="{L("grown-ups.html")}">For parents and teachers</a></p></section></div></article>'''
    b.page('privacy.html', 'Privacy & accessibility', 'How the Grade 5 site handles privacy, analytics and ads, and how it supports students with different accessibility needs.', privacy, 'about')
