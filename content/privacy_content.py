"""The Airheads Lite privacy policy, as approved by Adam on 30 November 2026.

Source: the Claude Doc "Airheads Lite — Privacy Policy (draft)", rev 61, with the drafting notes
in square brackets and the checklist left out. Change the doc first, then this file, so the two match.

Each section is (id, heading, html). The id is the anchor other pages link to: the launch-list
form links to #launch-list, so keep that id.
"""

# The day the policy went live on lite.airheads.app. Change it only when the policy itself changes.
EFFECTIVE = '30 November 2026'
EFFECTIVE_ISO = '2026-11-30'
UPDATED = '11 December 2026'
UPDATED_ISO = '2026-12-11'

EMAIL = '<a href="mailto:hello@airheads.app">hello@airheads.app</a>'


def bullets(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def lead(items):
    """Bullets that start with a bold lead-in, as in the doc."""
    return bullets(f'<b>{b}</b> {t}' for b, t in items)


def table(head, rows):
    th = ''.join(f'<th scope="col">{h}</th>' for h in head)
    # data-label lets phones show each row as a small card with the column name above each value
    tr = ''.join('<tr>' + ''.join(f'<td data-label="{h}">{c}</td>' for h, c in zip(head, r)) + '</tr>' for r in rows)
    return f'<div class="table-scroll"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


SECTIONS = [
    ('who-we-are', 'Who we are', f'''
<p>Airheads Lite (&ldquo;Lite&rdquo;) is made and run by Full Circle Website Design Ltd, a company registered in England and Wales. In this policy &ldquo;we&rdquo; and &ldquo;us&rdquo; mean that company, and &ldquo;you&rdquo; means the person who has a Lite account.</p>
{bullets([
    'Address: 13 Clover Way, Kempston, MK42 7FZ',
    'Company number: 15867511',
    "Registered with the Information Commissioner&rsquo;s Office, registration number ZB794753",
    f'Privacy questions: {EMAIL}',
])}
<p>This policy covers the Lite app on iPhone and Android and the Lite website. It does not cover the separate Airheads custom CRM service.</p>'''),

    ('two-kinds', 'Two kinds of information', f'''
<p>Lite holds two kinds of personal information, and our role is different for each.</p>
{table(['Information', 'Whose it is', 'Our role'], [
    ['Your own account details', 'Yours', 'We decide how it is used (the &ldquo;controller&rdquo;)'],
    ['The contacts, notes, deals and diary entries you store about your customers', 'Your business&rsquo;s',
     'We store and process it only on your instructions (the &ldquo;processor&rdquo;)'],
])}
<p>You are responsible for the details you keep about your own customers, including having a proper reason to hold them and telling your customers how you use them. We look after that information for you and do not use it for our own purposes. The <a href="/terms#your-customers-details">Terms of Use</a> set out our duties to you as your processor.</p>
<p>The rest of this policy is mainly about the first kind: information about you.</p>'''),

    ('what-we-collect', 'What we collect about you', f'''
<p>We collect only what Lite needs to work.</p>
{lead([
    ('Account details:', 'your name, your email address and a password. If you sign in with Apple or Google, we receive the name and email address that service passes to us, and no password.'),
    ('Subscription status:', 'whether you are on the free plan or Pro, and when a subscription starts, renews or ends. Apple or Google takes the payment. We never see or store your card details.'),
    ('Usage counts:', 'how many contacts, open deals and Scout actions your account has used, so we can apply your plan&rsquo;s limits.'),
    ('Device and technical details:', 'the type of phone, the app version and a notification token, so the app can sync and send the reminders you ask for. We also collect crash reports and simple usage statistics, such as which screens are used, so we can fix faults and improve Lite. These are never used for advertising and are never sold.'),
    ('Messages you send us:', 'anything you write to our support address.'),
    ('Feature suggestions:', 'ideas you send from Settings, Suggest a feature, and whether you have said we may email you about them. We use them to plan new features, and we only email you about an idea if you ticked the box to say we may.'),
])}
<p>What Lite does not collect:</p>
{lead([
    ('Your address book.', 'Lite imports only the contacts you tick. It never uploads the whole list.'),
    ('Your calls.', 'Lite does not record or listen to phone calls, and it does not read your call history.'),
    ('Messages you send.', 'When you send a text, email or WhatsApp from Lite, your own app sends it. Lite records only that you started one.'),
    ('Your location.', ''),
    ('Advertising data.', 'Lite has no adverts and no advertising trackers.'),
])}'''),

    ('how-we-use', 'How we use your information', f'''
<p>UK data protection law requires a legal reason for each use. These are ours.</p>
{table(['What we do', 'Our legal reason'], [
    ['Create your account, sign you in, sync your data between your phone and our servers', 'It is needed to provide the service you signed up for (contract)'],
    ['Apply your plan&rsquo;s limits and unlock Pro when you subscribe', 'Contract'],
    ['Send password reset emails and important notices about the service', 'Contract'],
    ['Send the reminders and notifications you switch on', 'Your consent, which you can withdraw in your phone&rsquo;s settings'],
    ['Send what you say or type to Scout to our AI provider', 'Your consent, given on the Scout permission screen'],
    ['Keep Lite secure, prevent misuse, fix faults and understand how Lite is used so we can improve it', 'Our legitimate interest in running a safe, reliable service'],
    ['Answer your support messages', 'Our legitimate interest in helping our customers'],
    ['Keep records the law requires, such as for tax', 'Legal obligation'],
])}
<p>We do not sell your information, and we do not use it for advertising.</p>'''),

    ('scout', 'Scout and AI', f'''
<p>Scout is the assistant inside Lite. It is optional, and Lite works without it.</p>
{lead([
    ('What is sent.', 'When you use Scout, the words you say or type, and the details Scout needs to act on them (such as the contact&rsquo;s name and the deal it relates to), are sent to our AI provider, Anthropic. This can include your customers&rsquo; names and details.'),
    ('Why.', 'So your words can be turned into a note, a follow-up, a diary entry, a deal update or a draft message.'),
    ('Your permission.', 'Lite asks before Scout is used for the first time. Nothing is sent to Anthropic until you agree. We keep a record of when you agree to Scout or switch it off, and which wording you were shown, for as long as you have an account.'),
    ('You stay in control.', 'Scout only gets changes ready. You check them before anything is saved. Scout never sends a message for you and never deletes anything.'),
    ('Speech.', 'When you tap Tell Scout or Tap and speak, Lite asks your phone to listen and turn what you say into text, which appears in the box for you to check. Wherever your phone can do this on the device itself, your voice never leaves the phone. On some phones, Apple (on iPhone) or Google (on Android) turn the speech into text on their own servers, under their own privacy policies. Lite does not record or keep your voice; only the text is used. Lite asks for permission to use the microphone the first time, and you can turn it off in your phone&rsquo;s settings and type instead.'),
    ('Turning it off.', 'You can switch Scout off in Settings at any time. From then on nothing more is sent to Anthropic.'),
    ('What Anthropic keeps.', 'Anthropic&rsquo;s published policy for its business service is to delete what is sent, and what it sends back, within 30 days, and not to use it to train its AI models. It may keep material for longer where the law requires it or where its safety systems flag a breach of its usage rules.'),
])}
<p>We do not use your information to make automated decisions that have a legal or similarly significant effect on you. Scout gets changes ready for you to approve; it decides nothing on its own.</p>'''),

    ('news-and-offers', 'News and offers', f'''
<p>We send you marketing only if you have said yes.</p>
{lead([
    ('What it is.', 'News about new Lite features, tips, and offers such as a discount on Pro.'),
    ('How it reaches you.', 'By email, by a notification on your phone, or as a message inside the app.'),
    ('Your choice.', 'When you create your account there is an optional box for email, left unticked unless you tick it. Email and phone notifications each have their own switch in Settings, both off unless you turn them on, and you can change your mind at any time. Every marketing email also has an unsubscribe link. Saying no does not affect how Lite works.'),
    ('What it is not.', 'Messages you need in order to use Lite, such as a password reset, a billing problem or a change to these terms, are not marketing. We send those whatever you choose.'),
    ('Nobody else&rsquo;s marketing.', 'We never pass your details to another company for its marketing.'),
])}
<p>Our legal reason for sending marketing is your consent.</p>'''),

    ('launch-list', 'The launch list', f'''
<p>Before Lite is available, you can ask to be told when it launches, using the form on lite.airheads.app.</p>
{lead([
    ('What we collect.', 'Your email address, and the date and time you agreed. Brevo, the company that sends our emails, also records when you confirmed and whether you open our emails or click their links.'),
    ('What we send.', 'An email on the day Lite launches, and occasional news about Lite. Nothing else, and never anyone else&rsquo;s marketing.'),
    ('Your choice.', 'The form has a box that is left unticked unless you tick it. After you send the form we email you once to check the address is yours, and you only join the list when you tap the link in that email.'),
    ('Leaving.', f'Every email has an unsubscribe link, or email {EMAIL}. We then stop at once.'),
    ('How long we keep it.', 'Until you unsubscribe. If you have not opened any of our emails for two years, we take you off the list. If you never tap the confirmation link, you are not added.'),
])}
<p>Our legal reason for the launch list is your consent.</p>'''),

    ('sharing', 'Who we share information with', f'''
<p>We share information only with the companies that help us run Lite. Each one may use it only to provide its service to us.</p>
{table(['Company', 'What it does for Lite', 'What it handles'], [
    ['Supabase', 'Database, sign-in and file storage', 'Your account and everything you store in Lite'],
    ['Anthropic', 'The AI behind Scout', 'What you say or type to Scout, only if you have agreed'],
    ['RevenueCat', 'Tells the app whether you have a Pro subscription', 'An account identifier and your subscription status'],
    ['Expo', 'Builds the app and delivers updates and notifications', 'Device and technical details'],
    ['Sentry', 'Tells us when the app crashes or hits an error, so we can fix it', 'Technical details of the error and your phone, such as the phone model, operating system and app version. It is set up not to collect your name, email address or anything you store in Lite'],
    ['Apple', 'App Store, payments, Sign in with Apple', 'Your purchase, and your name and email if you sign in with Apple'],
    ['Google', 'Google Play, payments, Sign in with Google', 'Your purchase, and your name and email if you sign in with Google'],
    ['Brevo', 'Sends our emails: account emails such as sign-up confirmation and password resets, and the launch list', 'Your email address, when you agreed and confirmed, and whether you open or click our emails'],
])}
<p>We may also share information if the law requires it, or with a buyer if the business is ever sold, in which case this policy would continue to protect it.</p>'''),

    ('storage', 'Where your information is stored', f'''
<p>The main copy of your data is held in the United Kingdom, in a Supabase database hosted in London.</p>
{lead([
    ('On your phone.', 'Lite keeps a working copy on your phone so it works with no signal. Signing out removes that copy.'),
    ('Security.', 'Data is encrypted when it travels and when it is stored. Each account&rsquo;s data is walled off so no other account can read it.'),
    ('Outside the UK.', 'Some of the companies listed above are based in the United States, so some information is processed there, such as what you send to Scout and your subscription status. When information leaves the UK we rely on safeguards recognised by UK law. Supabase, Anthropic and RevenueCat use standard contractual clauses together with the UK addendum approved by the Information Commissioner. Expo is certified under the UK extension to the EU-US Data Privacy Framework. Sentry stores crash reports on servers in Germany, in the European Union, and is certified under the UK extension to the EU-US Data Privacy Framework for any access from the United States. Brevo, which sends our emails, stores email addresses on servers in the European Union, which UK law recognises as giving adequate protection. Brevo&rsquo;s own staff and suppliers may access that information from the United States, India or Canada for support and maintenance, and Brevo protects those transfers with standard contractual clauses with the UK addendum or, for US companies, the UK extension to the EU-US Data Privacy Framework.'),
])}'''),

    ('website-and-cookies', 'The Lite website and cookies', '''
<p>The Lite website holds the pages that support the app: this policy, the terms, help, the account deletion page and the launch list sign-up. It sets no tracking or advertising cookies. If you close the launch list pop-up, or sign up through it, your browser remembers that for 30 days so the pop-up does not keep appearing; this is stored only in your browser, and nothing else is kept there.</p>'''),

    ('keeping', 'How long we keep it', f'''
<p>We keep your information for as long as you have an account, and remove it when you delete the account. If you are on the free plan and do not sign in for 12 months, we close the account and delete its data. We email you at least 30 days beforehand, and signing in during that time keeps the account open. This does not apply while you have a Pro subscription.</p>
{table(['Information', 'How long'], [
    ['Your account and everything you store in Lite', 'Until you delete it, delete your account, or we close a free account that has not been used for 12 months'],
    ['Backups', 'Daily backups are kept for 7 days, then overwritten'],
    ['The copy on your phone', 'Until you sign out or remove the app'],
    ['What you send to Scout', 'Deleted by Anthropic within 30 days, unless the law or a flagged breach of its usage rules requires longer'],
    ['Crash reports', 'Deleted by Sentry within 90 days'],
    ['Support messages', '2 years after the conversation ends'],
    ['Feature suggestions', 'Until you delete your account, or sooner if you ask us to remove them'],
    ['Records the law requires us to keep', 'As long as the law requires'],
])}
<p>If you move from Pro to the free plan, nothing you have saved is deleted. You go back to the free plan&rsquo;s limits: you cannot add contacts or open deals until you are under the free limit for each, and Scout returns to the free monthly allowance. Deleting a few records does not free up space until you are below the free limit. Photos and files you have already added stay viewable, but you cannot add new ones on the free plan.</p>
<p>We keep a record of your marketing choices for as long as you have an account. If you opt out of marketing, we keep a record of that choice so that we do not email you again by mistake. If you delete your account, we keep only a scrambled (hashed) form of your email address on a do-not-contact list, for the same reason. Your address cannot be read back from it; it can only be used to check that we do not send you marketing.</p>'''),

    ('your-rights', 'Your rights', f'''
<p>UK data protection law gives you rights over your own information. You can:</p>
{bullets([
    'ask for a copy of it',
    'ask us to correct it if it is wrong',
    'ask us to delete it',
    'ask us to stop or limit how we use it',
    'object to a use that relies on our legitimate interests',
    'take your data elsewhere, using the export in Settings',
    'withdraw a consent you have given, such as for Scout or notifications',
])}
<p>To use any of these, email us at {EMAIL}. We reply within one month and there is no charge.</p>
<p>If one of your own customers asks you about the details you hold on them in Lite, that request is for you to answer. We will help you with it if you ask.</p>
<p>If you are unhappy with how we have handled your information, please tell us first so we can put it right. You also have the right to complain to the Information Commissioner&rsquo;s Office at <a href="https://ico.org.uk/">ico.org.uk</a> or on <a href="tel:+443031231113">0303 123 1113</a>.</p>'''),

    ('outside-the-uk', 'If you live outside the UK', '''
<p>Lite is run from the United Kingdom. Wherever you live, your information is stored and handled as this policy describes, and you have the rights listed above. If the law where you live gives you further rights, you have those as well, and you can also complain to the data protection regulator in your own country.</p>
<p>Lite is not currently offered in the European Economic Area, which is the European Union plus Iceland, Liechtenstein and Norway. Scout is available only in countries our AI provider supports.</p>'''),

    ('deleting-your-account', 'Deleting your account', '''
<p>You can delete your account yourself, in the app, at any time.</p>
<ol class="legal-steps">
<li>Open Settings and choose Delete account.</li>
<li>Export your data first if you want a copy. Deletion cannot be undone.</li>
<li>Confirm.</li>
</ol>
<p>Your account and everything stored in it are removed from our live database straight away, and from our backups within 7 days as they are overwritten.</p>
<p>Deleting your account does not cancel a Pro subscription, because Apple or Google runs the billing. Cancel the subscription in your App Store or Google Play settings first.</p>
<p>If you cannot get into the app, you can ask us to delete your account from the <a href="/delete-account">account deletion page</a> on the Lite website.</p>'''),

    ('children-changes-contact', 'Children, changes and contact', f'''
<p>Lite is a business tool for adults. It is not intended for anyone under 18, and we do not knowingly collect information from children.</p>
<p>If we change this policy, we will post the new version here with its date. If a change affects how we use your information in an important way, we will tell you in the app or by email before it takes effect.</p>
<p>Questions about this policy or your information: {EMAIL}, or write to Full Circle Website Design Ltd, 13 Clover Way, Kempston, MK42 7FZ.</p>
<p>This policy takes effect on {EFFECTIVE}. The parts about the Lite app apply from the day Lite is available in the App Store and Google Play. It was last updated on {UPDATED}, to cover Lite listening when you tap Tell Scout.</p>'''),
]
