# Guide articles for faircopyscores.com. Each entry becomes /guides/<slug>/.
# body is HTML; {fig:template-slug:kind:caption} inserts a score image.

GUIDES = [
    {
        'slug': 'orchestral-score-order',
        'date': '2026-12-02',
        'kicker': 'Guide',
        'title': 'Orchestral score order: how to list the instruments in a full score',
        'seo_title': 'Orchestral Score Order: Instrument Order in a Full Score',
        'desc': 'The standard order of instruments in an orchestral score, from piccolo to double bass, including where saxophones, harp, piano, choir, and soloists go.',
        'lede': 'Every conductor reads a full score from the top down in the same order. Put the instruments where they expect them and they will find every entry at a glance.',
        'body': '''
<h2>The four families, top to bottom</h2>
<p>A full score is arranged in families, always in this order:</p>
<ol>
<li><strong>Woodwinds</strong></li>
<li><strong>Brass</strong></li>
<li><strong>Percussion</strong>, including timpani</li>
<li><strong>Strings</strong></li>
</ol>
<p>Instruments that sit outside those families, such as harp, keyboards, soloists, and choir, go between the percussion and the strings.</p>

<h2>Woodwinds</h2>
<p>Within each family, instruments run from highest to lowest, with the auxiliary instrument next to its parent:</p>
<ol>
<li>Piccolo</li>
<li>Flutes (alto flute after the flutes)</li>
<li>Oboes</li>
<li>English horn (cor anglais)</li>
<li>Clarinets (E♭ clarinet above the B♭ clarinets)</li>
<li>Bass clarinet</li>
<li>Saxophones, if used: soprano, alto, tenor, baritone</li>
<li>Bassoons</li>
<li>Contrabassoon</li>
</ol>
<p>When a flutist doubles piccolo, the staff is usually labelled with the player number, for example "Flutes 1.2" and "Piccolo 3". Saxophones sit between the clarinets and the bassoons in orchestral scores.</p>

<h2>Brass</h2>
<p>The one exception to "highest at the top": in an orchestral score the horns sit above the trumpets.</p>
<ol>
<li>Horns in F</li>
<li>Trumpets</li>
<li>Trombones</li>
<li>Bass trombone</li>
<li>Tuba</li>
</ol>
<p>Four horns are usually written on two staves, horns 1 and 3 on the upper and 2 and 4 on the lower, because 1 and 3 are the high horns and 2 and 4 the low ones.</p>

<h2>Percussion</h2>
<ol>
<li>Timpani</li>
<li>Pitched and unpitched percussion, usually grouped by player: "Percussion 1", "Percussion 2" and so on</li>
</ol>
<p>Naming staves by player rather than by instrument keeps the score short and tells the section exactly who plays what. A percussion list at the front of the score says which instruments each player needs.</p>

<h2>Harp, keyboards, soloists, and choir</h2>
<ol>
<li>Harp</li>
<li>Keyboards: piano, celesta, organ (with its pedal staff)</li>
<li>Vocal or instrumental soloists</li>
<li>Choir</li>
</ol>
<p>Soloists and choir go directly above the strings, so the conductor can see the words and the string writing that supports them together.</p>

<h2>Strings</h2>
<ol>
<li>Violin I</li>
<li>Violin II</li>
<li>Viola</li>
<li>Cello</li>
<li>Double bass</li>
</ol>
{fig:the-ravel:score:A full score in standard order: woodwinds, brass, timpani, percussion, organ, harp, choir, and strings.}

<h2>Brackets and barlines</h2>
<p>Each family gets its own bracket on the left of the system, and barlines run through each family but break between families. That makes the four groups easy to see even on a crowded page. Piano, organ, and harp use a brace rather than a bracket.</p>

<h2>Film and commercial scores</h2>
<p>Studio scores follow the same order, with a rhythm section (drums, bass, guitar, and keyboards) placed after the percussion and before harp. Synths and pre-recorded tracks usually go just above the strings or on a separate reference staff at the bottom.</p>

<h2>Instrumentation page</h2>
<p>Professional scores repeat the same order on an instrumentation page at the front. The free <a href="/title-page-generator/">title page generator</a> reads the instruments from your score and lays out that page for you.</p>
''',
    },
    {
        'slug': 'how-to-format-orchestral-parts',
        'date': '2026-12-02',
        'kicker': 'Guide',
        'title': 'How to format orchestral parts that players can read',
        'seo_title': 'How to Format Orchestral Parts: A Checklist',
        'desc': 'A checklist for professional orchestral parts: paper size, headers and page numbers, page turns, multirests, cues, rehearsal marks, tacet pages, and printing.',
        'lede': 'Players never see the score. The part is the whole of your piece as far as they are concerned, and it has to work at sight, under a stand light, with a page turn coming.',
        'body': '''
<h2>1. Paper size</h2>
<p>In the US, orchestral parts are usually printed on 9 × 12 in paper. Larger 10 × 13 in is also used, especially in theatre. In the UK and Europe, parts are usually A4, and some publishers use the larger B4. Letter paper (8.5 × 11 in) works for small ensembles but feels cramped for orchestral parts. See <a href="/guides/a3-vs-tabloid-paper-size-scores/">A3 vs tabloid</a> for score sizes.</p>

<h2>2. A title on the first page, a header on every page</h2>
<p>The first page needs the title, composer, and arranger, and the part name in the top left corner, large enough to read from a step away. Every following page should repeat the part name and title in a running header, with a page number. On a session, pages get separated. A player should be able to pick up any loose page and know what it is.</p>
{fig:the-ravel:flute-part:A part's first page: part name top left, title, credits, and a version in the footer.}

<h2>3. Page turns</h2>
<p>Plan page turns before anything else. A turn needs a few bars of rest at the bottom right of a right-hand page, enough time to turn without stopping. If the music never rests, put the turn where the player can drop out for a moment, or add a "V.S." (volti subito, turn quickly) and keep the next page's first system easy. Never make a player turn in the middle of a solo.</p>

<h2>4. Multirests and counting</h2>
<p>Combine empty bars into multirests and show the number clearly. Break multirests at every rehearsal mark, double barline, key or time signature change, and tempo change, so a player counting forty bars can check their place along the way.</p>

<h2>5. Cues</h2>
<p>After a long rest, add a small cue of something the player will clearly hear, usually the last two to four bars before they come in, labelled with the instrument. Cues stop wrong entries, and they make a conductor's life far easier in rehearsal.</p>

<h2>6. Rehearsal marks and bar numbers</h2>
<p>Use large, boxed or circled rehearsal letters or numbers that match the score exactly. Number the first bar of every system at least; studio parts often number every bar.</p>

<h2>7. Tempo marks and instructions</h2>
<p>Tempo changes, metronome marks, and instructions like "mute" or "change to piccolo" belong above the staff, early enough to act on. Give instrument changes at least a few bars, and repeat the change at the entry: "Piccolo" over the first note.</p>

<h2>8. Tacet pages</h2>
<p>If a player does not play in a movement or a cue, give them a page that says so: the title, and "TACET" in large letters. That way the book stays in order and nobody wonders whether a page is missing.</p>

<h2>9. Staff size and spacing</h2>
<p>Parts use a larger staff than scores, because they are read from further away. A staff of around 7 mm is common for orchestral parts. Leave room between systems for dynamics and markings, and keep the number of systems per page even from page to page.</p>

<h2>10. Proof, then print</h2>
<p>Play through each part against the score, or at least check every entry, rest count, key change, and dynamic. Print a test page at full size and put it on a music stand: what looks fine on screen often turns out too small in the hall.</p>

<div class="callout">
<h2>Parts that are already set up</h2>
<p>Every Fair Copy template comes with 24 parts already laid out this way: titles, running headers, page numbers, tacet pages, and the right paper sizes for the US and UK/EU.</p>
<div class="actions"><a class="btn btn-solid" href="/#templates">See the templates</a></div>
</div>
''',
    },
    {
        'slug': 'a3-vs-tabloid-paper-size-scores',
        'date': '2026-12-02',
        'kicker': 'Guide',
        'title': 'A3 vs tabloid: paper sizes for scores and parts',
        'seo_title': 'A3 vs Tabloid (11×17): Paper Sizes for Scores and Parts',
        'desc': 'A3 vs tabloid (11 × 17 in) and A4 vs 9 × 12 in for orchestral scores and parts: exact sizes, which to use where, and how to print one on the other.',
        'lede': 'American and European orchestras use different paper. If your score is going overseas, or coming back, here is what the sizes are and how to make them fit.',
        'body': '''
<h2>The four sizes at a glance</h2>
<div class="compare" style="margin-top:20px"><table>
<thead><tr><th>Use</th><th>US</th><th>UK and Europe</th></tr></thead>
<tbody>
<tr><th scope="row">Full score</th><td>Tabloid, 11 × 17 in (279 × 432 mm)</td><td>A3, 297 × 420 mm (11.7 × 16.5 in)</td></tr>
<tr><th scope="row">Parts</th><td>9 × 12 in (229 × 305 mm)</td><td>A4, 210 × 297 mm (8.3 × 11.7 in)</td></tr>
</tbody></table></div>

<h2>A3 vs tabloid</h2>
<p>The two score sizes are close but not the same shape. A3 is about 18 mm wider and 12 mm shorter than tabloid. A score laid out for tabloid will fit on A3 if you print it at about 97%, with slightly wider side margins. Going the other way, an A3 score prints on tabloid at about 94%, which is fine for a score but noticeably smaller.</p>
<p>If the score is for a European orchestra, set it up in A3 from the start rather than scaling: the staff size and margins will be exactly right, and the librarian will not have to adjust anything.</p>

<h2>A4 vs 9 × 12 in</h2>
<p>Parts differ more. A4 is narrower and slightly shorter than 9 × 12 in. A 9 × 12 part printed on A4 has to shrink to about 92%, which makes the music smaller than players are used to. For parts, it is better to have a separate A4 layout than to scale.</p>
<p>US orchestras also sometimes use 10 × 13 in for parts, and some European publishers use B4 (250 × 353 mm). Ask the librarian if you are unsure.</p>

<h2>Letter paper</h2>
<p>Letter (8.5 × 11 in) is the everyday US office size. It is fine for a lead sheet or a small ensemble, but too small for an orchestral score and a little cramped for orchestral parts.</p>

<h2>Setting the size in Sibelius</h2>
<p>Choose the page size in Layout › Document Setup before you start entering music. Changing it later reflows every system and every page turn. Parts have their own page size, set in Parts › Part Appearance.</p>
{fig:the-shostakovich:score:A tabloid full score. The same layout exists as an A3 file in every Fair Copy template.}

<h2>Sending scores abroad</h2>
<p>If you send PDFs to a European orchestra, send A3 and A4 versions, or check that the librarian is happy to print your US sizes scaled. Many will print tabloid scores on A3 without complaint, but parts printed at 92% make for an unhappy section.</p>

<div class="callout">
<h2>Both sizes, already done</h2>
<p>Every Fair Copy template is formatted for US paper (11 × 17 in score, 9 × 12 in parts) and UK/EU paper (A3 score, A4 parts), so you can send the right set to any orchestra.</p>
<div class="actions"><a class="btn btn-solid" href="/#templates">See the templates</a></div>
</div>
''',
    },
]
