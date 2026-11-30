"""The Airheads Lite terms of use, published on Adam's go-ahead of 30 November 2026.

Source: the Claude Doc "Airheads Lite — Terms of Use (draft)", rev 24, with the drafting notes
in square brackets and the checklist left out. Change the doc first, then this file, so the two match.

Each section is (id, heading, html).
"""
from privacy_content import bullets, lead, table, EMAIL

# The day the terms went live on lite.airheads.app. Change it only when the terms themselves change.
EFFECTIVE = '30 November 2026'
EFFECTIVE_ISO = '2026-11-30'

PRIVACY = '<a href="/privacy-policy">Privacy Policy</a>'

SECTIONS = [
    ('about-these-terms', 'About these terms', f'''
<p>These terms are the agreement between you and us for your use of Airheads Lite (&ldquo;Lite&rdquo;), on iPhone, Android and the Lite website.</p>
{lead([
    ('Who we are.', 'Lite is provided by Full Circle Website Design Ltd, a company registered in England and Wales, company number 15867511, registered office 13 Clover Way, Kempston, MK42 7FZ. &ldquo;We&rdquo; and &ldquo;us&rdquo; mean that company.'),
    ('Who Lite is for.', 'Lite is a tool for running a business. By using it you confirm you are using it for your business, trade or profession.'),
    ('How you agree.', 'You agree to these terms when you create an account. If you do not agree, please do not use Lite.'),
    ('Other documents.', f'Our {PRIVACY} explains how we use information about you. It sits alongside these terms.'),
    ('Where Lite is offered.', 'Lite is offered in the countries where it appears in the App Store and Google Play. Lite and its support are in English. Some features, including Scout, may not be available in every country.'),
])}'''),

    ('your-account', 'Your account', f'''
<p>You need an account to use Lite, and you are responsible for what happens in it.</p>
{bullets([
    'You must be 18 or over.',
    'Give us accurate details and keep them up to date, especially your email address.',
    'An account is for one person. Do not share your sign-in details.',
    f'Keep your password and your phone secure. Tell us straight away at {EMAIL} if you think someone else has got into your account.',
    'If you sign in with Apple or Google, their terms cover that sign-in.',
])}'''),

    ('plans-and-limits', 'Plans and limits', f'''
<p>Lite has a free plan and a paid plan called Pro. Each plan is for one user.</p>
{table(['What you get', 'Free', 'Pro'], [
    ['Contacts', 'Up to 50', 'Unlimited, with a fair-use ceiling of 10,000'],
    ['Open deals', 'Up to 5', 'Unlimited'],
    ['Scout actions', '25 a month', '300 a month'],
    ['Photos and files', 'None', 'Up to 5 GB'],
    ['Follow-ups, Today screen, diary, working offline, export', 'Included', 'Included'],
])}
{bullets([
    'Won and lost deals do not count towards the open deals limit.',
    'Scout allowances reset each month and unused actions do not carry over.',
    'When you reach a limit, Lite tells you and you cannot add more of that item until you are under the limit or move to Pro. Nothing you have already saved is removed.',
    'We may change what each plan includes. If a change reduces what you already have, we will give you notice as set out under <a href="#changes-law-and-contact">Changes to these terms</a>.',
])}'''),

    ('pro-subscriptions', 'Pro subscriptions', f'''
<p>Pro is a subscription bought inside the app and billed by Apple or Google, not by us.</p>
{lead([
    ('Price.', 'In the UK, Pro costs &pound;9.99 a month or &pound;79.99 a year, including VAT. In other countries the price is the one shown in your store before you buy.'),
    ('Free trial.', 'New Pro subscribers get a 7-day free trial. If you do not cancel before the trial ends, the subscription starts and you are charged.'),
    ('Renewal.', 'Your subscription renews automatically at the end of each month or year, at the price then in force, until you cancel.'),
    ('Cancelling.', 'Cancel at any time in your App Store or Google Play subscription settings. You keep Pro until the end of the period you have paid for. Deleting the app or your Lite account does not cancel the subscription.'),
    ('Refunds.', f'Apple or Google takes the payment, so refunds are requested from them and decided under their policies. On the App Store, use Report a Problem. On Google Play, use the refund request in your order history. If the store refers you to us, email {EMAIL}: we give a refund where the law requires one, or where Lite did not work as described and we could not put it right. If you are a consumer in the UK you may have a legal right to cancel a new subscription within 14 days, and the store explains how. Nothing in these terms reduces your legal rights.'),
    ('Price changes.', 'If we change the price, the store will tell you in advance and you can cancel before the new price applies.'),
    ('Leaving Pro.', 'If your subscription ends, your account returns to the free plan. Nothing you have saved is deleted. You cannot add contacts or open deals until you are under the free limit for each, so deleting a few records does not free up space. Photos and files you have already added stay viewable, but you cannot add new ones. Scout returns to the free monthly allowance.'),
])}'''),

    ('scout', 'Scout', f'''
<p>Scout is the AI assistant inside Lite. It is optional, and Lite works without it.</p>
{lead([
    ('What it does.', 'Scout turns what you say or type into a note, a follow-up, a diary entry, a deal update or a draft message.'),
    ('You check its work.', 'Scout shows you what it has prepared and nothing is saved until you approve it. Scout never sends a message for you and never deletes anything.'),
    ('It can be wrong.', 'Scout uses artificial intelligence and can mishear, misunderstand or get details wrong. You are responsible for checking what it prepares before you save or send it.'),
    ('Not advice.', 'Anything Scout writes is a draft to help you. It is not legal, financial or other professional advice.'),
    ('Allowance.', 'One Scout action is one request that Scout carries out. Your plan sets how many you have each month. When the allowance runs out, Scout pauses until the next month or until you move to Pro.'),
    ('Your permission.', f'Scout sends what you tell it to our AI provider, as the {PRIVACY} explains. Lite asks for your agreement before Scout is first used, and you can turn Scout off in Settings.'),
])}'''),

    ('your-content', 'Your content', f'''
<p>Everything you put into Lite stays yours: your contacts, notes, deals, diary entries, photos and files.</p>
{lead([
    ('What you allow us to do.', 'You give us permission to store, copy and process your content only so far as we need to in order to run Lite for you, including keeping backups and syncing between your phone and our servers.'),
    ('What you are responsible for.', 'You must have the right to hold the information you put into Lite, including a proper reason under data protection law to keep your customers&rsquo; details. You are responsible for the messages you send from Lite through your own phone, email or WhatsApp.'),
    ('Exporting.', 'You can export your content from Settings at any time.'),
    ('Our software.', 'Lite itself, including its design, code, name and logo, belongs to us. We give you a personal, non-transferable right to use it under these terms. You must not copy it, take it apart or resell it.'),
])}'''),

    ('acceptable-use', 'Acceptable use', f'''
<p>Use Lite to run your own business, lawfully and fairly. You must not:</p>
{bullets([
    'use Lite for anything illegal, or to store information you have no right to hold',
    'use Lite to send spam or marketing that breaks the law',
    'try to get into another person&rsquo;s account or data, or test or break Lite&rsquo;s security',
    'copy, resell or rent out Lite, or build a competing product from it',
    'use automated tools to overload Lite or to take data from it in bulk, apart from your own export',
    'get round a plan&rsquo;s limits, for example by opening several free accounts for one business',
    'use Scout to produce content that is unlawful or harmful, or in a way that breaks our AI provider&rsquo;s usage rules',
])}
<p>If you break these rules we may suspend or close your account, as set out under <a href="#ending-your-account">Ending your account</a>.</p>'''),

    ('your-customers-details', 'Your customers&rsquo; details', f'''
<p>When you store details about your own customers in Lite, you decide why and how they are used and we look after them for you. In data protection law you are the &ldquo;controller&rdquo; and we are your &ldquo;processor&rdquo;. This section is our data processing agreement with you.</p>
{table(['Detail', 'What it covers'], [
    ['What we process', 'The contacts, notes, deals, diary entries, photos and files you store in Lite'],
    ['Whose data', 'Your customers, prospects, suppliers and other business contacts'],
    ['Kinds of data', 'Names, phone numbers, email and postal addresses, job details, notes you write, appointments, photos and files'],
    ['Why', 'To provide Lite to you: storing, syncing, backing up and displaying your data, and running Scout when you use it'],
    ['How long', 'For as long as you have an account, then deleted as set out below'],
])}
<p>We will:</p>
<ol>
<li>process your customers&rsquo; details only on your instructions, which are these terms and the way you use Lite, unless the law requires otherwise</li>
<li>make sure everyone who works with the data for us is bound to keep it confidential</li>
<li>keep it secure, including encryption when it travels and when it is stored, and separation between accounts</li>
<li>use other companies to help us (&ldquo;sub-processors&rdquo;) only under a written contract that protects the data to the same standard. Our current sub-processors are listed in the <a href="/privacy-policy#sharing">Privacy Policy</a>. We will tell you before we add or replace one, and you can object by closing your account</li>
<li>help you respond when one of your customers asks to see, correct or delete their data</li>
<li>tell you without undue delay if we become aware of a breach affecting your data, and help you meet your own duties to report it</li>
<li>move data outside the UK only with the safeguards UK law requires, as described in the <a href="/privacy-policy#storage">Privacy Policy</a></li>
<li>delete your data when your account is deleted, as described under <a href="#ending-your-account">Ending your account</a>, unless the law requires us to keep it</li>
<li>give you the information you reasonably need to check we are keeping to this section</li>
</ol>
<p>You confirm that you are entitled to give us your customers&rsquo; details and that your instructions to us are lawful.</p>'''),

    ('the-service', 'The service', f'''
<p>We aim to keep Lite working well, but we cannot promise it will always be available or free of faults.</p>
{lead([
    ('Offline.', 'Lite keeps a working copy on your phone so you can use it with no signal. Changes sync when you are back online. Scout and syncing need a connection.'),
    ('Maintenance and faults.', 'Lite may be unavailable at times for maintenance or because of a fault, ours or a supplier&rsquo;s. We will try to keep any interruption short.'),
    ('Updates.', 'We release updates through the App Store and Google Play. You may need the latest version for Lite to keep working properly.'),
    ('Changes.', 'We may add, change or remove features. If we remove something important that you rely on, we will give you notice.'),
    ('Backups.', 'We back up our systems daily to protect against our own failures. This is not a personal backup service. Export your data regularly if you want your own copy.'),
    ('Other services.', 'Lite works with services we do not control, such as your phone&rsquo;s dialler, your email app, WhatsApp, Apple and Google. We are not responsible for those services.'),
])}'''),

    ('our-responsibility', 'Our responsibility to you', f'''
<p>We will provide Lite with reasonable care and skill. The limits below apply because Lite is a low-cost tool for business use.</p>
{lead([
    ('What we never limit.', 'Nothing in these terms limits our liability for death or personal injury caused by our negligence, for fraud, or for anything else the law does not allow us to limit.'),
    ('What we are not liable for.', 'We are not liable for loss of profit, loss of business or business opportunity, loss of goodwill, or any indirect loss. We are not liable for loss caused by something outside our reasonable control, by a service we do not run, or by you not keeping to these terms.'),
    ('Scout.', 'We are not liable for loss caused by acting on something Scout prepared that you did not check.'),
    ('Your data.', 'If we lose your data through our own fault, we will do what we reasonably can to restore it from our backups.'),
    ('The cap.', 'Our total liability to you in any 12 months is limited to the amount you paid for Lite in the 12 months before the claim, or &pound;100 if you are on the free plan.'),
])}
<p><b>If the law treats you as a consumer.</b> Lite is sold for business use, but if consumer law applies to you, you have legal rights that these terms do not reduce. Lite must be as described, fit for its purpose and of satisfactory quality. If Lite damages your device or your other digital content because we did not use reasonable care and skill, we will repair the damage or pay you compensation. The exclusions and the cap above do not apply to those rights. <a href="https://www.citizensadvice.org.uk/">Citizens Advice</a> can tell you more about your rights.</p>'''),

    ('ending-your-account', 'Ending your account', f'''
<p>You can stop using Lite at any time, and you can delete your account yourself in Settings.</p>
{lead([
    ('If you delete your account.', 'Your account and everything in it are removed from our live database straight away, and from our backups within 7 days. This cannot be undone, so export your data first if you want a copy. Cancel any Pro subscription in your store settings as well, because deleting your account does not cancel it.'),
    ('Unused free accounts.', 'If you are on the free plan and do not sign in for 12 months, we may close your account and delete its data. We will email you at least 30 days beforehand, and signing in during that time keeps the account open. This does not apply while you have a Pro subscription.'),
    ('If we suspend or close your account.', 'We may do this if you seriously or repeatedly break these terms, if we must by law, or if your use puts Lite or other users at risk. Where we reasonably can, we will warn you first and give you the chance to put things right and to export your data.'),
    ('If we stop providing Lite.', 'We will give you at least 30 days&rsquo; notice and the chance to export your data.'),
    ('What continues.', 'The sections on our responsibility to you, your content, and the law that applies continue after your account ends.'),
])}'''),

    ('app-store-and-google-play', 'App Store and Google Play', f'''
<p>You get Lite from Apple&rsquo;s App Store or Google Play, and their terms apply to your use of the store. These terms are between you and us, not between you and Apple or Google.</p>
<p>If you downloaded Lite from the App Store:</p>
{lead([
    ('Who the agreement is with.', 'These terms are between you and us only, not Apple. We alone are responsible for Lite and its content. If anything here conflicts with the usage rules in the Apple Media Services Terms and Conditions, those rules apply.'),
    ('Your licence.', 'We give you a non-transferable licence to use Lite on Apple-branded products that you own or control, as the Usage Rules in the Apple Media Services Terms and Conditions allow. Other accounts linked to yours through Family Sharing or volume purchasing may also use it where Apple allows.'),
    ('Maintenance and support.', 'We alone are responsible for maintaining and supporting Lite. Apple has no obligation to provide either.'),
    ('Warranty.', 'We alone are responsible for any warranty on Lite. If Lite fails to meet a warranty that applies, you may tell Apple and Apple will refund the price you paid for it, if any. As far as the law allows, Apple has no other warranty obligation for Lite, and any other claim or loss from that failure is our responsibility.'),
    ('Claims about Lite.', 'We, not Apple, are responsible for dealing with any claim you or anyone else has about Lite or your use of it, including product liability claims, claims that Lite does not meet a legal requirement, and claims under consumer protection, privacy or similar laws.'),
    ('Intellectual property.', 'If anyone claims that Lite, or your use of it, infringes their intellectual property rights, we alone, not Apple, are responsible for investigating, defending, settling and discharging the claim.'),
    ('Legal compliance.', 'You confirm that you are not in a country under a US government embargo or one the US government has designated as &ldquo;terrorist supporting&rdquo;, and that you are not on any US government list of prohibited or restricted parties.'),
    ('Other people&rsquo;s terms.', 'When you use Lite you must keep to any other agreements that apply to you, such as your mobile network&rsquo;s terms and the terms of your email or messaging apps.'),
    ('Apple&rsquo;s rights.', 'Apple and its subsidiaries are third-party beneficiaries of these terms. Once you accept these terms, Apple has the right to enforce them against you.'),
])}
<p>If you downloaded Lite from Google Play, Google&rsquo;s own terms cover your use of the store. Google is not a party to these terms and is not responsible for Lite or for supporting it.</p>'''),

    ('changes-law-and-contact', 'Changes, law and contact', f'''
{lead([
    ('Changes to these terms.', 'We may change these terms. For a change that matters, we will tell you in the app or by email at least 30 days before it takes effect. If you do not agree, you can stop using Lite and delete your account before then. Carrying on using Lite after the change means you accept it.'),
    ('If part of these terms cannot be enforced.', 'The rest still applies.'),
    ('Passing on the agreement.', 'We may transfer our rights and duties under these terms to another company, for example if the business is sold, and will tell you if we do. You may not transfer yours.'),
    ('The law that applies.', 'These terms are governed by the law of England and Wales. If you are a consumer living in another country, you keep any protection that your own country&rsquo;s law says cannot be taken away, and you can bring a claim in your local courts. If you live in Scotland or Northern Ireland you can bring a claim there. Otherwise the courts of England and Wales will deal with any dispute.'),
    ('Talk to us first.', f'If something has gone wrong, email {EMAIL} and we will try to put it right.'),
    ('Contact.', f'Full Circle Website Design Ltd, 13 Clover Way, Kempston, MK42 7FZ. Email: {EMAIL}. Telephone: <a href="tel:+441234854401">01234 854401</a>.'),
])}
<p>These terms were published on {EFFECTIVE} and apply from the day you create a Lite account.</p>'''),
]
