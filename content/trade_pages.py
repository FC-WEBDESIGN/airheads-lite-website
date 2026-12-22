"""One page per trade for Airheads Lite, built by trade_page() in build.py.

Everything here must match what the app really does: contacts, follow-ups, a diary, deals
(Enquiry, Quote requested, Quoted, Won, Lost), one-tap call, text, email and WhatsApp, offline use
and Scout. Lite does not write quotes, invoices or certificates, store photos, or repeat reminders
on its own, so no page may say it does.
"""

SHARED_FAQ = [
    ('Does it work with WhatsApp?',
     'Yes. Tap WhatsApp on a contact or follow-up and Lite opens a chat with that customer in your own WhatsApp. Scout can also write a '
     'message for you to check and send yourself. Lite never sends anything on its own.'),
    ('Does it work without a signal?',
     'Yes. Lite keeps a copy of your records on your phone, so you can add, change and tick things off with no signal. Your changes are sent '
     'when you are back online. Scout needs a connection, because it works on our server.'),
    ('How much does it cost?',
     'The free plan holds up to 50 contacts, 5 open deals and 25 Scout actions a month, with no card needed. Pro is from &pound;6.67 a month, billed yearly at &pound;79.99, or &pound;9.99 if you pay monthly. '
     'It holds up to 10,000 contacts and gives you 300 Scout actions a month.'),
]

TRADE_PAGES = [
    dict(
        path='/crm-app-for-plumbers', crumb='CRM app for plumbers', name='Plumbers and heating engineers',
        title='CRM App for Plumbers and Heating Engineers | Airheads Lite',
        desc=('A simple CRM app for plumbers and heating engineers: customers, call-outs, quotes to chase and service dates on your phone, '
              'with an AI assistant to do the admin. Free plan.'),
        h1='A simple CRM app for plumbers and heating engineers, made for the van',
        lead=('Airheads Lite is a CRM app for plumbers that keeps every customer, call-out and quote you are waiting on in your pocket. Say what '
              'happened after a job and Scout, the built-in AI assistant, does the admin.'),
        phone=('Thursday 3 December', ('Mrs Ahmed', 'Was due Monday', 'Book the annual boiler service'), ('Jane Bell', '09:30', 'Leak under the kitchen sink')),
        fixes_h='Where plumbers lose work, and how Lite stops it',
        fixes=[('Services go unbooked', 'You fit a boiler, promise to come back next year, and by then the customer has forgotten you too.',
                'Give the customer a follow-up for next year. When it comes round, Today puts it at the top.'),
               ('Notes from under the sink', 'Writing up a call-out with wet hands, on your knees in someone&rsquo;s kitchen, does not happen.',
                'Tap and talk. Scout writes the note, books the next visit and moves the job on.'),
               ('Quotes go cold', 'You price a new boiler, send it, then the week takes over and nobody chases it.',
                'Every quote gets a follow-up date, and Today puts the overdue ones at the top.'),
               ('No signal in the loft', 'Lofts, airing cupboards and basements are where apps give up.',
                'Lite keeps a copy on your phone and catches up when you are back online.')],
        examples=[('&ldquo;Boiler service for Mrs Ahmed again next March&rdquo;', 'A follow-up for next March, with a reminder'),
                  ('&ldquo;New customer, Jane Bell, leak at 14 Mill Road&rdquo;', 'A new contact with a deal at Enquiry'),
                  ('&ldquo;Quoted Dave two thousand four hundred for the boiler, chase Friday&rdquo;', 'The deal at Quoted, &pound;2,400, and a follow-up for Friday'),
                  ('&ldquo;Power flush at the Coles&rsquo; on Tuesday at 9&rdquo;', 'A diary visit linked to the Coles')],
        faq_h='Questions plumbers ask',
        faq=[('Is there a CRM app for plumbers that reminds me about boiler services?',
              'Yes. Give the customer a follow-up for the date the service is due, and Lite reminds you when it comes round, so you can get in '
              'touch first. It reminds you, not the customer, and each follow-up is a single date rather than one that repeats on its own.'),
             ('Does it write quotes, invoices or gas safety certificates?',
              'No. Lite keeps your customers, follow-ups, diary and deals in one place, so keep using your quoting, invoicing and certificate apps '
              'alongside it. We keep adding to Lite based on what people ask for, so tap Suggest a feature in the app to tell us what you need.')] + SHARED_FAQ,
    ),
    dict(
        path='/crm-app-for-electricians', crumb='CRM app for electricians', name='Electricians',
        title='CRM App for Electricians on Your Phone | Airheads Lite',
        desc=('A simple CRM app for electricians: customers, site visits, quotes to chase and inspection dates on your phone, with an AI '
              'assistant to do the admin. Free plan.'),
        h1='A simple CRM app for electricians, made for the van, not the office',
        lead=('Airheads Lite is a CRM app for electricians that keeps every customer, site visit and quote you are waiting on in your pocket. Say '
              'what happened after a job and Scout, the built-in AI assistant, does the admin.'),
        phone=('Thursday 3 December', ('Tom Reid', 'Was due Monday', 'Send the rewire price'), ('Mark Hill', '11:00', 'Inspection at Station Road')),
        fixes_h='Where electricians lose work, and how Lite stops it',
        fixes=[('Inspections slip past', 'A landlord&rsquo;s inspection is due in a year&rsquo;s time, and nobody remembers until it is late.',
                'Give the customer a follow-up for the due date. When it comes round, Today puts it at the top.'),
               ('Quote requests pile up', 'Three people ask for a price in one day and one of them never hears back.',
                'Every request becomes a deal at Quote requested, with a follow-up so none is missed.'),
               ('Notes from the meter cupboard', 'Writing up a visit with a torch in your mouth does not happen.',
                'Tap and talk. Scout writes the note, books the next visit and moves the job on.'),
               ('Customers in five places', 'Some in WhatsApp, some in texts, some in a notebook in the van.',
                'One timeline per customer, with call, text, email and WhatsApp a tap away.')],
        examples=[('&ldquo;Tom wants the rewire quote by Friday&rdquo;', 'A deal at Quote requested, and a follow-up for Thursday'),
                  ('&ldquo;Inspection at the Lees&rsquo; rental due next November&rdquo;', 'A follow-up for next November, with a reminder'),
                  ('&ldquo;Extra sockets at Dave&rsquo;s, about six hundred quid&rdquo;', 'The deal updated to &pound;600'),
                  ('&ldquo;New landlord, Mark Hill, three flats on Station Road&rdquo;', 'A new contact with a note')],
        faq_h='Questions electricians ask',
        faq=[('Can a CRM app for electricians remind me when an inspection is due?',
              'Yes. Give the customer or landlord a follow-up for the date the inspection is due, and Lite reminds you when it comes round. It '
              'reminds you, not the customer, and each follow-up is a single date rather than one that repeats on its own.'),
             ('Does it produce electrical certificates or invoices?',
              'No. Keep using your certification and invoicing apps. Lite makes sure the people behind them are never forgotten: customers, '
              'follow-ups, diary and deals in one place. Tap Suggest a feature in the app to tell us what you need next.')] + SHARED_FAQ,
    ),
    dict(
        path='/crm-app-for-roofers', crumb='CRM app for roofers', name='Roofers',
        title='CRM App for Roofers on Your Phone | Airheads Lite',
        desc=('A simple CRM app for roofers: customers, roof surveys, quotes to chase and follow-ups on your phone, with an AI assistant to '
              'do the admin. Free plan.'),
        h1='A simple CRM app for roofers, made for the van, not the office',
        lead=('Airheads Lite is a CRM app for roofers that keeps every customer, roof survey and quote you are waiting on in your pocket. Say '
              'what happened after a survey and Scout, the built-in AI assistant, does the admin.'),
        phone=('Thursday 3 December', ('The Bells', 'Was due Monday', 'Chase the re-roof quote'), ('Sarah Cole', '10:00', 'Roof survey')),
        fixes_h='Where roofers lose work, and how Lite stops it',
        fixes=[('Big quotes go cold', 'A re-roof is a big decision, the customer goes quiet, and the week takes over.',
                'Every quote gets a follow-up date, and Today puts the overdue ones at the top.'),
               ('Notes from the ladder', 'Writing up a survey in the wind and rain, halfway up a ladder, does not happen.',
                'Tap and talk once you are down. Scout writes the note, books the next visit and moves the job on.'),
               ('Leads from everywhere', 'Calls, texts, neighbours knocking while you are on a job.',
                'Say &ldquo;new lead&rdquo; and Scout adds the contact and the deal for you to check.'),
               ('Customers in five places', 'Some in WhatsApp, some in texts, some in a notebook in the van.',
                'One timeline per customer, with call, text, email and WhatsApp a tap away.')],
        examples=[('&ldquo;Survey at the Coles&rsquo; on Tuesday at 10&rdquo;', 'A diary visit linked to Sarah Cole'),
                  ('&ldquo;New lead, Mike Grant, ridge tiles at 22 Park Lane&rdquo;', 'A new contact with a deal at Enquiry'),
                  ('&ldquo;Quoted the Bells six and a half grand for the re-roof, chase next week&rdquo;', 'The deal at Quoted, &pound;6,500, and a follow-up'),
                  ('&ldquo;Gutter clean for Helen next autumn&rdquo;', 'A follow-up for next autumn, with a reminder')],
        faq_h='Questions roofers ask',
        faq=[('What is the best CRM app for roofers working on their own?',
              'One you will actually use from the van. Lite is built for that: customers, follow-ups, a diary and the quotes you are chasing on one '
              'phone, and you can tell Scout what happened instead of typing. The free plan covers up to 50 contacts.'),
             ('Does it write quotes or invoices, or store roof photos?',
              'No. Keep using your quoting and invoicing apps and your phone&rsquo;s camera for photos. Lite makes sure every customer behind '
              'them is followed up. Tap Suggest a feature in the app to tell us what you need next.')] + SHARED_FAQ,
    ),
    dict(
        path='/crm-app-for-builders', crumb='CRM app for builders', name='Builders',
        title='CRM App for Builders on Your Phone | Airheads Lite',
        desc=('A simple CRM app for builders: customers, site visits, quotes to chase and follow-ups on your phone, with an AI assistant to '
              'do the admin. Free plan.'),
        h1='A simple CRM app for builders, made for the site, not the office',
        lead=('Airheads Lite is a CRM app for builders that keeps every customer, site visit and quote you are waiting on in your pocket. Say '
              'what happened after a visit and Scout, the built-in AI assistant, does the admin.'),
        phone=('Thursday 3 December', ('Gary Pike', 'Was due Monday', 'Chase the garage conversion price'), ('The Patels', '14:00', 'Site visit for the extension')),
        fixes_h='Where builders lose work, and how Lite stops it',
        fixes=[('Big quotes go cold', 'An extension or conversion takes weeks to decide, and the customer drifts to someone who called back.',
                'Every quote gets a follow-up date, and Today puts the overdue ones at the top.'),
               ('Site visits in your head', 'You promise to pop round on Thursday and it never makes it into a diary.',
                'Say it and Scout gets the visit ready for your diary, linked to the customer, for you to check.'),
               ('Notes on the back of your hand', 'Writing up a visit with dusty hands, standing on a site, does not happen.',
                'Tap and talk. Scout writes the note and moves the job on.'),
               ('No signal on site', 'New builds, cellars and back gardens are where apps give up.',
                'Lite keeps a copy on your phone and catches up when you are back online.')],
        examples=[('&ldquo;Extension at the Patels&rsquo;, site visit Thursday at 2&rdquo;', 'A diary visit linked to the Patels'),
                  ('&ldquo;Quoted Gary eighteen grand for the garage conversion&rdquo;', 'The deal at Quoted, &pound;18,000'),
                  ('&ldquo;New lead, Lisa Hart, wants a loft conversion&rdquo;', 'A new contact with a deal at Enquiry'),
                  ('&ldquo;The Kerrs said yes to the patio, starting on the 3rd&rdquo;', 'The job moved to Won, and a diary visit for the 3rd')],
        faq_h='Questions builders ask',
        faq=[('Is there a simple CRM app for builders?',
              'Yes. Airheads Lite keeps customers, site visits, follow-ups and the quotes you are chasing on your phone, and you can tell Scout what '
              'happened instead of typing. It is made for builders working on their own or in a small team.'),
             ('Does it write quotes or manage the project on site?',
              'No. Lite is a CRM: it makes sure every customer and quote is followed up. Keep using your quoting, invoicing and project apps '
              'alongside it. For a bigger firm, the Airheads custom CRM service at airheads.app builds a full system around your business.')] + SHARED_FAQ,
    ),
]
