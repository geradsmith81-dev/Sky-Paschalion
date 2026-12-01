# Saints' days: sources, coverage and limits

Added 24 November 2026. The saints' days in `saints_data.py` (281 saints, 444 dated commemorations) were
compiled in four research tracks, one per rite family. Each date was checked against at least one source that
gives it for that church; movable rules were checked against published calendars for at least two years where
one could be found. The saint summaries are original wording; where a saint appears in several rites, one
summary written to suit every church was kept and the sources were combined. Coverage is the major saints of
each church, not the full daily calendar. The four track reports follow, unchanged apart from heading levels.

General limits:

* Latin dates are the nominal dates of the General Roman Calendar. Displacement by Sundays, solemnities, Lent,
  Holy Week, the Easter Octave and 17-24 December is not modelled (24 displaced memorials in 2026), and
  national or diocesan calendars are not modelled.
* Byzantine Greek Catholic churches receive the general Menaion dates; national saints were added only where a
  church calendar was found (none for ten Greek Catholic churches). Transfers out of Holy Week (e.g. St George
  to Bright Monday) are not modelled.
* Coptic Catholic, Ethiopian Catholic and Eritrean Catholic coverage rests on the shared Synaxarium and is
  provisional.
* Armenian Catholic and the Armenian Patriarchate of Jerusalem use the Armenian Apostolic rules without a
  church-specific check. The Syriac Catholic Church has one entry and the Ancient Church of the East none,
  because no calendar of saints was found for them.

## Saints' days for Sky Paschalion: Latin Church (General Roman Calendar)

Data file: saints_latin.json. Scope: rite `latin` (tradition `latin_catholic`, Gregorian calendar).

### Counts
- 109 saints, 109 day entries. All entries are fixed dates (`"cal": "own"`, which is Gregorian for this church) with `"rites": ["latin"]`.
- Rank `major`: 19 entries. These are the feasts of saints in the General Roman Calendar: the apostles and evangelists, the Conversion of St Paul, the Chair of St Peter, St Mary Magdalene, St Lawrence, the Archangels, St Stephen and the Holy Innocents.
- Rank `saint`: 64 obligatory memorials and 26 selected optional memorials. Each entry's `note` states its rank in the General Roman Calendar.
- Checker (`saints_check.py`, tradition `latin_catholic`): **0 schema problems** for 2025, 2026 and 2027, with 109 dated commemorations in each year.

### Churches covered
- Latin Church (`latin_catholic`) only.

### What is included
- Every feast and every obligatory memorial of a saint in the current General Roman Calendar. This includes the 2021 memorial of Sts Martha, Mary and Lazarus (29 Jul) and Mary Magdalene's rank as a feast since 2016.
- Two days are each split into two chips that share one celebration:
  - 2 Jan: `s_basil_great` and `s_gregory_nazianzen`.
  - 3 May: `s_philip_apostle` and `s_james_brother_of_the_lord`.
  The notes say so.
- 29 Sep is `s_michael_archangel`, with a note that Gabriel and Raphael are included.
- 29 Aug is `s_beheading_of_john_the_baptist`. 22 Feb is `s_chair_of_peter`. 25 Jan is `s_conversion_of_paul`.
- Selected optional memorials (well-known saints, recent additions, Doctors of the Church and Eastern saints): St Blaise (3 Feb), St Josephine Bakhita (8 Feb), St Gregory of Narek (27 Feb), St Patrick (17 Mar), St George (23 Apr), St John of Ávila (10 May), St Bede the Venerable (25 May), St Ephrem the Syrian (9 Jun), Sts John Fisher and Thomas More (22 Jun), St Cyril of Alexandria (27 Jun), St Bridget of Sweden (23 Jul), St Sharbel Makhluf (24 Jul), St Teresa Benedicta of the Cross (Edith Stein) (9 Aug), St Teresa of Calcutta (5 Sep), St Hildegard of Bingen (17 Sep), Sts Cosmas and Damian (26 Sep), St Faustina Kowalska (5 Oct), St John Henry Newman (9 Oct), St John Paul II (22 Oct), St Martin de Porres (3 Nov), St Albert the Great (15 Nov), St Catherine of Alexandria (25 Nov), St John Damascene (4 Dec), St Nicholas (6 Dec), St Juan Diego Cuauhtlatoatzin (9 Dec), St Thomas Becket (29 Dec).

### Excluded by design
- Marian and Christological celebrations, and the dedications of the Lateran, St Mary Major and the basilicas of Sts Peter and Paul.
- Everything already in the app's `latin` feast list: St Joseph, Nativity of St John the Baptist, Sts Peter and Paul, All Saints, All Souls, and the others.
- St Valentine, who is not in the General Roman Calendar.
- These 81 optional memorials of saints, to keep the calendar to what a wall calendar would show: 7 Jan: Saint Raymond of Penyafort; 13 Jan: Saint Hilary; 20 Jan: Saint Fabian; 20 Jan: Saint Sebastian; 27 Jan: Saint Angela Merici; 3 Feb: Saint Ansgar; 8 Feb: Saint Jerome Emiliani; 17 Feb: The Seven Holy Founders of the Servite Order; 21 Feb: Saint Peter Damian; 4 Mar: Saint Casimir; 8 Mar: Saint John of God; 9 Mar: Saint Frances of Rome; 18 Mar: Saint Cyril of Jerusalem; 23 Mar: Saint Turibius of Mongrovejo; 2 Apr: Saint Francis of Paola; 4 Apr: Saint Isidore; 5 Apr: Saint Vincent Ferrer; 13 Apr: Saint Martin I; 21 Apr: Saint Anselm; 23 Apr: Saint Adalbert; 24 Apr: Saint Fidelis of Sigmaringen; 28 Apr: Saint Peter Chanel; 28 Apr: Saint Louis Grignon de Montfort; 30 Apr: Saint Pius V; 1 May: Saint Joseph the Worker; 12 May: Saints Nereus and Achilleus; 12 May: Saint Pancras; 18 May: Saint John I; 20 May: Saint Bernardine of Siena; 21 May: Saint Christopher Magallanes; 22 May: Saint Rita of Cascia; 25 May: Saint Gregory VII; 25 May: Saint Mary Magdalene de' Pazzi; 27 May: Saint Augustine of Canterbury; 29 May: Saint Paul VI; 2 Jun: Saints Marcellinus and Peter; 6 Jun: Saint Norbert; 19 Jun: Saint Romuald; 22 Jun: Saint Paulinus of Nola; 30 Jun: The First Martyrs of Holy Roman Church; 4 Jul: Saint Elizabeth of Portugal; 5 Jul: Saint Anthony Zaccaria; 6 Jul: Saint Maria Goretti; 9 Jul: Saint Augustine Zhao Rong; 14 Jul: Saint Camillus de Lellis; 20 Jul: Saint Apollinaris; 21 Jul: Saint Lawrence of Brindisi; 30 Jul: Saint Peter Chrysologus; 2 Aug: Saint Eusebius of Vercelli; 2 Aug: Saint Peter Julian Eymard; 7 Aug: Saint Sixtus II; 7 Aug: Saint Cajetan; 12 Aug: Saint Jane Frances de Chantal; 13 Aug: Saints Pontian; 16 Aug: Saint Stephen of Hungary; 19 Aug: Saint John Eudes; 23 Aug: Saint Rose of Lima; 25 Aug: Saint Louis; 25 Aug: Saint Joseph Calasanz; 9 Sep: Saint Peter Claver; 17 Sep: Saint Robert Bellarmine; 19 Sep: Saint Januarius; 28 Sep: Saint Wenceslaus; 28 Sep: Saint Lawrence Ruiz and Companions; 6 Oct: Saint Bruno; 9 Oct: Saint Denis; 9 Oct: Saint John Leonardi; 11 Oct: Saint John XXIII; 14 Oct: Saint Callistus I; 16 Oct: Saint Hedwig; 19 Oct: Saints John de Brébeuf; 19 Oct: Saint Paul of the Cross; 23 Oct: Saint John of Capistrano; 16 Nov: Saint Margaret of Scotland; 16 Nov: Saint Gertrude; 23 Nov: Saint Clement I; 23 Nov: Saint Columban; 11 Dec: Saint Damasus I; 21 Dec: Saint Peter Canisius; 23 Dec: Saint John of Kanty; 31 Dec: Saint Sylvester I.

### Uncertainties and limits
1. **Precedence is not modelled.** The app shows each saint on the nominal date every year. In practice, Roman Rite precedence rules omit a feast or memorial that falls on a Sunday, a solemnity, or a day of Holy Week or the Easter Octave. On Lenten weekdays and from 17 to 24 Dec, memorials become commemorations only. Each affected entry has a note ending "(not modelled)". The Liturgical Calendar API shows these displacements:
   - 2025, displaced (not celebrated): Sts Timothy and Titus (01-26); St Polycarp (02-23); St George (04-23); St Mark (04-25); St Bede the Venerable (05-25); St Justin Martyr (06-01); St Ephrem the Syrian (06-09); Sts John Fisher and Thomas More (06-22); St Cyril of Alexandria (06-27); St Lawrence (08-10); St Bartholomew (08-24); St Matthew (09-21); St Faustina Kowalska (10-05); St Andrew (11-30); St Ambrose (12-07); St John of the Cross (12-14); Holy Innocents (12-28).
   - 2026, displaced: Conversion of St Paul (01-25); St Josephine Bakhita (02-08); Chair of St Peter (02-22); St John Baptist de La Salle (04-07); St Stanislaus (04-11); St James, brother of the Lord (05-03); St Philip the Apostle (05-03); St John of Ávila (05-10); St Matthias (05-14); St Bede the Venerable (05-25); St Aloysius Gonzaga (06-21); St Irenaeus (06-28); Sts Joachim and Anne (07-26); St Teresa Benedicta of the Cross (Edith Stein) (08-09); St John Chrysostom (09-13); Sts Andrew Kim Tae-gon, Paul Chong Ha-sang and Companions (09-20); St Vincent de Paul (09-27); St Francis of Assisi (10-04); St Luke (10-18); St Albert the Great (11-15); St Cecilia (11-22); St Nicholas (12-06); St Lucy (12-13); St John the Apostle (12-27).
   - 2027 (through 27 Nov), displaced: St Anthony the Great (01-17); St Francis de Sales (01-24); St John Bosco (01-31); St Scholastica (02-10); Sts Cyril and Methodius (02-14); Sts Perpetua and Felicity (03-07); St Stanislaus (04-11); St Mark (04-25); St Athanasius (05-02); St Anthony of Padua (06-13); St Cyril of Alexandria (06-27); St Benedict (07-11); St James, son of Zebedee (07-25); St Alphonsus Liguori (08-01); St Dominic (08-08); Beheading of St John the Baptist (08-29); St Teresa of Calcutta (09-05); Sts Cosmas and Damian (09-26); St Ignatius of Antioch (10-17).
2. **National and diocesan calendars are not modelled.** Examples: St Patrick is a solemnity in Ireland, St George in England, and Sts Cyril and Methodius in some Slavic countries. Bishops' conferences also move some days.
3. **Gaps in the sources.**
   - The Liturgical Calendar API still ranks Mary Magdalene as a memorial. The rank of feast follows the 2016 decree.
   - The API does not yet include St John Henry Newman (9 Oct), whose entry relies on the decree published on 3 Feb 2026.
   - The Wikipedia list omits St John of Ávila (10 May). That date relies on the 2021 decree and the API.
4. **3 May identification.** The Latin Church identifies James son of Alphaeus with James the brother of the Lord, so the shared key `s_james_brother_of_the_lord` is used there. Byzantine churches keep the two separately, on 9 and 23 October. The shared text states this difference.
5. **Shared keys.** Texts for the shared canonical keys are written to be valid in all churches. The other track agents may write different texts for the same keys, so the integrator should choose one per key.
6. **Text checking.** The summaries are original wording drawn from general knowledge and the cited Wikipedia articles. Dates and statistics in them were checked by hand but not against a second source for every sentence.

### Verification
- All 109 dates were checked against the Wikipedia "General Roman Calendar" list (wikitext fetched 24 Nov 2026). For 108 of them, the Liturgical Calendar API (General Roman Calendar for 2025, 2026 and 2027, with Vatican decrees applied) independently confirms the date: wherever the API lists the celebration, the date the checker prints agrees with it in all three years, with 0 mismatches.
- Additions since 2016 were checked against the Vatican decrees: Mary Magdalene raised to a feast (2016); Gregory of Narek, John of Ávila and Hildegard (2021); Martha, Mary and Lazarus (2021); Teresa of Calcutta (decree of 24 Dec 2024, published 11 Feb 2025); Newman (decree of 9 Nov 2025, published 3 Feb 2026).
- All dates are fixed, so no movable rule needed checking over several years.

### Main sources
- Wikipedia, General Roman Calendar: https://en.wikipedia.org/wiki/General_Roman_Calendar
- Liturgical Calendar API (General Roman Calendar): https://litcal.johnromanodorazio.com/api/v5/calendar/2026 (also /2025 and /2027)
- 2021 decree on the three Doctors: https://www.vatican.va/roman_curia/congregations/ccdds/documents/rc_con_ccdds_doc_20210125_decreto-dottori_en.html
- 2021 decree on Martha, Mary and Lazarus: https://www.ewtn.com/catholicism/library/in-the-household-of-bethany-28967
- 2016 decree on Mary Magdalene: https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2016/06/10/160610b.html
- 2025 decree on Teresa of Calcutta: https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2025/02/11/250211b.html
- 2026 decree on Newman: https://press.vatican.va/content/salastampa/en/bollettino/pubblico/2026/02/03/260203a.html
- A Wikipedia article for each saint, given in the `sources` field of each `saints` entry.

## Saints' days for Sky Paschalion: Byzantine rite

File: saints_byzantine.json. It contains **126 saints** and **154 day entries**. saints_check.py reports **0 schema problems** for 2025, 2026 and 2027.

### Coverage
- **General Byzantine entries** (76, `rites: ['byzantine']`) apply to all 33 Byzantine-rite churches. They cover the major saints of the fixed Menaion: the apostles and evangelists, the great martyrs, the Cappadocian and Alexandrian Fathers, the archangels, Nicholas, Spyridon and others. They also cover eight movable commemorations: Theodore Saturday, the 2nd, 4th and 5th Sundays of Lent, the Myrrhbearers, and the Fathers of the First, Fourth and Seventh Councils. All dates are kept in each church's own calendar (`cal: own`).
- **Church-specific entries** (78, `traditions`), by tradition key:

  - russian_orthodox: 20
  - orthodox_church_in_america: 19
  - bulgarian_orthodox: 11
  - ruthenian_greek_catholic: 9
  - ukrainian_greek_catholic: 9
  - cypriot_orthodox: 8
  - serbian_orthodox: 7
  - romanian_orthodox: 7
  - church_of_greece: 6
  - mount_athos: 6
  - finnish_orthodox: 6
  - constantinople: 5
  - georgian_orthodox: 5
  - alexandria_greek_orthodox: 4
  - jerusalem_greek_orthodox: 4
  - albanian_orthodox: 4
  - antioch_greek_orthodox: 3
  - orthodox_church_of_ukraine: 3
  - old_calendarists: 2
  - romanian_greek_catholic: 2
  - polish_orthodox: 2
  - slovak_greek_catholic: 2
  - czech_slovak_orthodox: 1

- No national entries: belarusian_greek_catholic, russian_greek_catholic, macedonian_greek_catholic, croatian_serbian_greek_catholic, hungarian_greek_catholic, bulgarian_greek_catholic, albanian_greek_catholic, melkite_greek_catholic, italo_albanian_catholic, greek_byzantine_catholic. These churches receive the general entries only, and no St Catherine or St Mercurius entry (see below).

### Usage differences handled
- **St Catherine and St Mercurius**: 24 Nov in Slavic usage (Russian, OCA, Ruthenian GC, UGCC, Bulgarian, Serbian) and 25 Nov in Greek usage (the Greek patriarchates and churches, Old Calendarists, Romanian Orthodox and Romanian GC, Finland).
- **St George**: Bulgaria keeps 6 May on the civil calendar. Autumn feasts are added for Georgia (Giorgoba, 10/23 Nov), Serbia (Đurđic, 3/16 Nov) and Russia (Yuriev Day, 26 Nov / 9 Dec).
- **St Spyridon**: the Ruthenian calendar keeps him on 11 Dec.
- **Rank overrides**, using exclude plus a separate entry: Mark is major for Alexandria, Barnabas for Cyprus, Athanasius the Athonite for Athos, and James the Brother of the Lord for Jerusalem.

### Rule-based dates verified for two years
| Commemoration | Rule | Verified against |
|---|---|---|
| Theodore Saturday, Palamas, Climacus, Mary of Egypt, Myrrhbearers, First Council | Pascha -43/-35/-21/-14/+14/+42 | OCA daily pages 2025 and 2026 |
| Fathers of the Fourth Council | Sunday after 12 Jul (13-19 Jul) | OCA 13 Jul 2025, 19 Jul 2026 |
| Fathers of the Seventh Council | Sunday after 10 Oct (11-17 Oct) | OCA 12 Oct 2025, 11 Oct 2026 |
| New Martyrs of Russia | Sunday after 21 Jan O.S. (nearest Sunday to 25 Jan O.S.) | Rule from drevo-info; 5 Feb 2023 (Ekaterinburg diocese); computed 9 Feb 2025 and 8 Feb 2026 |
| All Saints of Russia; Saints of North America | Pascha +63 | 22 Jun 2025 and 14 Jun 2026 (Russian parish and press pages; OCA) |
| Karelian Enlighteners (Finland) | Saturday after 30 Oct | ort.fi 1 Nov 2025 and 31 Oct 2026 |

### Main sources
- OCA Lives of the Saints, daily pages for every day of 2025 and 2026 (oca.org/saints/lives/YYYY/MM/DD)
- Wikipedia, 'Month Day (Eastern Orthodox liturgics)': all 366 pages, fetched through the MediaWiki API
- Metropolitan Cantor Institute (Byzantine Catholic Archeparchy of Pittsburgh), Calendar of Saints: Ruthenian usage
- UGCC official church calendar 2024 (ugcc.ua)
- Bulgarian Patriarchate monthly calendar 2026 (bg-patriarshia.bg)
- Finnish Orthodox Church calendar and memorial-day index (ort.fi)
- Serbian: slovoljubve.com 2026 calendar, molitvenik.rs, kalendarcrkveni.com
- Romanian: crestinortodox.ro, calendar-romanesc.ro, doxologia.ro
- Polish: cerkiew.pl; Slovak GC: grkathe.sk; Georgian: agenda.ge and Wikipedia
- Saint summaries are original wording. Each saint has a Wikipedia source (or an official church page where no article exists).

### Omissions and uncertainties
- Thirteen Syrian (Assyrian) Fathers, Georgia: no source found for a single joint commemoration date; omitted.
- David of Gareja (Garejoba, Georgia): movable date not confirmed; omitted.
- St Catherine and St Mercurius omitted for churches with no confirmed date. Confirmed 24 Nov (Slavic usage): Russian, OCA, Ruthenian GC, Ukrainian GC, Bulgarian, Serbian. Confirmed 25 Nov: Greek-usage patriarchates and churches, Old Calendarists, Romanian Orthodox and Romanian GC, Finland. Not confirmed (no entry): OCU, Georgian, Polish, Czech-Slovak, and the Belarusian, Russian, Slovak, Hungarian, Macedonian, Croatian-Serbian, Bulgarian, Albanian, Melkite, Italo-Albanian and Greek Byzantine Catholic churches.
- No national saints added for the Russian, Belarusian, Croatian-Serbian, Bulgarian, Macedonian, Hungarian, Albanian, Melkite, Italo-Albanian or Greek Byzantine Catholic churches, because no calendar source was found. Romanian GC has only St Catherine (25 Nov); its national saints were not sourced.
- OCU: Theodosius of the Caves and Boris and Gleb not sourced for the OCU, so they are given only to the Russian Orthodox Church and the UGCC.
- Bl. Vasil Hopko: the Ruthenian (Pittsburgh MCI) and Slovak calendars give 11 May; Wikipedia says US Greek Catholics keep 23 July. 11 May (MCI) is used for the Ruthenian church.
- Bl. Theodore Romzha is given to the Ruthenian church only (MCI); he is not sourced for the Slovak or Hungarian GC calendars.
- Ruthenian usage moves St Spyridon to 11 Dec because 12 Dec is Our Lady of Guadalupe (MCI). A separate entry models this.
- Bulgarian Church keeps St George on 6 May on the civil (Gregorian) calendar, although it is Revised Julian; modelled with cal 'gregorian'.
- Not modelled: transfer of St George to Bright Monday when 23 Apr falls before Pascha (Greek usage), and transfers of other feasts falling in Holy Week. Noted on the George entry.
- Canonical shared keys not used for Byzantine, by editorial choice (minor in Byzantine practice): s_patrick, s_benedict, s_augustine, s_jerome, s_leo_the_great, s_ambrose, s_isaac_the_syrian, s_jacob_of_nisibis, s_gregory_illuminator. Byzantine dates for them exist (e.g. Patrick 17 Mar, Jerome and Augustine 15 Jun) if wanted.
- Greek-usage Catholic churches (Melkite, Italo-Albanian, Greek Byzantine, Albanian GC, etc.) receive the general Menaion entries. Those dates come from the OCA, Wikipedia's Orthodox liturgics pages and the Ruthenian MCI calendar, not from each Catholic church's own calendar.
- Fathers of the Fourth and Seventh Councils (weekday rules) are verified for 2025 and 2026 against OCA (Revised Julian). Their Julian-calendar dates come from applying the same rule; they were not checked against a published Julian calendar.
- New Martyrs of Russia: the rule (Sunday nearest 25 Jan O.S.) comes from drevo-info and an Ekaterinburg diocese page for 2023 (5 Feb). The computed 2025 (9 Feb) and 2026 (8 Feb) dates follow the rule but were not checked against a 2025/2026 calendar page.
- Romanian national saints are sourced from Romanian calendar websites (crestinortodox.ro, calendar-romanesc.ro), not from the Patriarchate site basilica.ro, which was not accessed. The OCU dates are sourced from Ukrainian media that report the OCU calendar.
- Greek-church local saints (Nektarios, Dionysios, Porphyrios, Paisios, Lazarus, Epiphanius, Astius) are sourced from the OCA and from Wikipedia's Orthodox liturgics pages, which cite the Greek Great Synaxaristes. The goarch.org calendar was not reachable.
- Polish Orthodox follows the Julian calendar in the app; parishes using the new calendar are not modelled. Civil dates of Gabriel (3 May) and Maxim (6 Sep) agree with the Polish sources.
- Ranks (major vs saint) are editorial judgments based on the church's typikon marks where available (Bulgarian, Romanian and Serbian red-letter days) and are otherwise approximate.
- There are 154 day entries, against the suggested 100-130, because several saints have two commemorations and Catherine and Mercurius are split by usage.

## Saints' days for Sky Paschalion: Alexandrian (Coptic) and Ge'ez (Ethiopian/Eritrean) rites

Data file: [saints_coptic_ethiopian.json]({{artifact:1579d261-a055-4376-aef3-fc3f01a79173}})

### Counts
- 65 saints and 91 day entries: 55 Coptic-calendar entries and 36 Ethiopian-calendar entries.
- saints_check.py reports **0 schema problems** for 2025, 2026 and 2027.
- Days per church in 2026: Coptic Orthodox 55, Coptic Catholic 49, Ethiopian Orthodox 36, Eritrean Orthodox 36, Ethiopian Catholic 15, Eritrean Catholic 15. In 2027 the Coptic counts are 54 and 48 (see the 22 Koiak note below).
- All dates are fixed dates in the church's own calendar (`cal: coptic` / `cal: ethiopian`). There are no movable (Pascha-based) rules.

### Churches covered
coptic_orthodox and coptic_catholic (rite `alexandrian`); ethiopian_orthodox, eritrean_orthodox, ethiopian_catholic and eritrean_catholic (rite `geez`).

Scope rule:
- Apostles, biblical saints, archangels, martyrs and fathers from before 451, and Takla Haymanot (whom Wikipedia lists as venerated by all three Catholic churches of these rites) use `rites`.
- Saints venerated only by the Oriental Orthodox use `traditions`: coptic_orthodox for St Dioscorus of Alexandria, St Severus of Antioch, St Shenoute the Archimandrite, St Samuel the Confessor, St Abraam of Fayoum, St Kyrillos VI; ethiopian_orthodox and eritrean_orthodox for the native Ethiopian and Eritrean saints and the Ethiopian Gabriel and Uriel feasts.

### Verification
- Coptic: each date was read from the copticchurch.net Synaxarium day page (all 366 day pages were scraped and indexed). Where possible it was cross-checked against the same day in Budge's translation of the Ethiopic Synaxarium, whose day numbers mirror the Coptic ones.
- Several copticchurch.net pages repeat another day's entries. In these cases the date was settled by Budge and Wikipedia: James son of Zebedee on 17 Parmouti (not 2 Parmouti) and Severus on 14 Meshir (not 9 Meshir).
- Ethiopian: dates come from Budge, *The Book of the Saints of the Ethiopian Church* (1928, Wikisource), together with current EOTC sources: Mahibere Kidusan (eotcmk.org), the EOTC-MA 'Order of Calendar', and the St Mary EOTC Cathedral (Toronto) list of annual commemorations.
- Spot check: for all 91 entries the app's 2026 Gregorian date was compared with the Gregorian equivalent in Budge's day heading. All agree except St Thomas, where Budge's heading is internally inconsistent (see below).
- Known fixed points also agree, for example 22 Tobi = 30 Jan, 29 Koiak = 7 Jan, and Tahsas 19 = 28 Dec 2025 but 29 Dec 2027 (leap-year shift).
- No commemoration duplicates a feast already in the app: Peter and Paul, the Cross feasts and the Marian feasts were left out.
- Monthly Ethiopian (and Coptic Michael) commemorations are mentioned in the summary text or the entry `note`. Only the annual days are modelled.

### Coptic saints (50)
St Abanoub, St Abraam of Fayoum, St Andrew the Apostle, St Anthony the Great, St Athanasius the Great, St Barbara, St Barnabas the Apostle, St Bartholomew the Apostle, St Basil the Great, St Cyril of Alexandria, St Demiana, St Dioscorus of Alexandria, The Forty-Nine Martyrs of Scetis, St Gabriel the Archangel, St George, The Holy Innocents, St James, Brother of the Lord, St James, son of Alphaeus, St James the Apostle, son of Zebedee, St John the Apostle and Evangelist, St John Chrysostom, St John the Baptist, St John the Short, St Kyrillos VI, St Luke the Evangelist, St Macarius the Great, St Marina of Antioch, St Mark the Evangelist, St Mary Magdalene, St Mary of Egypt, St Matthew the Apostle and Evangelist, St Matthias the Apostle, St Menas, St Mercurius, St Michael the Archangel, St Moses the Black, St Nicholas of Myra, St Pachomius the Great, St Paul the First Hermit, St Peter, Seal of the Martyrs, St Philip the Apostle, St Pishoy, St Raphael the Archangel, St Samuel the Confessor, St Severus of Antioch, St Shenoute the Archimandrite, St Stephen the Protomartyr, St Takla Haymanot, St Thaddaeus the Apostle, St Thomas the Apostle

### Ethiopian/Eritrean saints (29)
Sts Abreha and Atsbeha, St Anthony the Great, St Aregawi (Za-Mika’el), St Arsema (Rhipsime), Sts Kirkos and Iyaluta (Cyricus and Julitta), St Ewostatewos, St Filipos of Debre Bizen, St Frumentius (Abba Salama), St Gabra Manfas Qeddus (Abo), St Gabriel the Archangel, St Garima (Isaac), St George, The Holy Innocents, St John the Apostle and Evangelist, St John the Baptist, St Lalibela (Gabra Masqal), St Libanos (Mata’e), St Mark the Evangelist, St Mercurius, St Michael the Archangel, St Moses the Black, St Raphael the Archangel, St Samuel of Waldebba, St Stephen the Protomartyr, St Takla Haymanot, St Thomas the Apostle, St Uriel the Archangel, St Walatta Petros, St Yared

Of these, the ones applied to the whole Ge'ez rite (including the Catholic churches) are: St Anthony the Great, St George, St John the Apostle and Evangelist, St John the Baptist, St Mark the Evangelist, St Mercurius, St Michael the Archangel, St Moses the Black, St Raphael the Archangel, St Stephen the Protomartyr, St Takla Haymanot, St Thomas the Apostle, The Holy Innocents.

### Omissions and uncertainties
- Coptic Catholic, Ethiopian Catholic and Eritrean Catholic: no saints' calendar specific to these churches was found. The rite-wide entries rest on Wikipedia's statement that the Coptic calendar is used by Coptic Catholics and on the shared Synaxarium tradition, so their Catholic coverage is provisional. Saints venerated only by the Oriental Orthodox (Dioscorus, Severus, Shenoute, Samuel the Confessor, Abraam, Kyrillos VI) and most native Ethiopian saints are limited to the Orthodox churches.
- Coptic Catholic fixed-calendar practice: the app notes a mixed calendar (outside Upper Egypt the Nativity may be kept on 25 Dec Gregorian). If Coptic Catholics keep saints' days on Gregorian dates, the Coptic-calendar dates here would be wrong for them; this is unverified.
- St Simon the Tanner: omitted. He is not in the copticchurch.net Synaxarium, and no source giving his day was found.
- St Gabriel, Coptic: 30 Paremhat ('Gabriel the Announcer') and 26 Paoni (consecration of his church) are omitted; only 22 Koiak and 13 Paoni are modelled. The brief's '13 Paona?' is confirmed as 13 Paoni.
- St Demiana: the brief's second date '12 Paona' is not confirmed. The Synaxarium gives the consecration of her church on 12 Pashons, and that date is used.
- St Kyrillos VI: the brief's '30 Abib?' is not confirmed. The Synaxarium has him on 30 Meshir (9 March, the day of his death in 1971), and that date is used.
- Gabra Manfas Qeddus: the brief's '30 Tikimt' is not confirmed. EOTC sources give 5 Tikimt (great annual feast) and 5 Megabit (departure), and those are used. The app computes 14 March for 5 Megabit, as Budge and EOTC-MA do; Mahibere Kidusan and Wikipedia print '13 March' (a one-day conversion difference in the source, not a different Ethiopian date).
- Uriel: Budge's Synaxarium manuscript places his festival on 21 Hamle; the modern EOTC-MA calendar gives 22 Hamle, which is used (noted in the entry).
- Kirkos and Iyaluta: the annual feast follows EOTC-MA (15 Tir); Budge's manuscript places their martyrdom on 16 Tir and also 19 Hamle. 19 Hamle is represented by the Gabriel entry.
- Abreha and Atsbeha (4 Tikimt): the only date source is Budge's Synaxarium. The Wikipedia navbox lists Ezana and Saizana on 1 October, which does not match, so this date is single-sourced.
- Libanos (3 Tir) and Filipos of Debre Bizen (5 Nehase) are sourced only from Budge's 1928 Synaxarium translation; current Eritrean practice was not checked separately.
- Ethiopian St Mark: 30 Miyazya follows Budge and the monthly 30th of Wikipedia's calendar page. EOTC-MA lists a 'Saint Mark' on 22 Tikimt, which Budge gives to St Luke, so EOTC-MA was not followed.
- St Thomas: Budge's heading for 26 Ginbot prints 'June 2', but his neighbouring headings imply June 3. The app's 3 June agrees with the arithmetic and with the Coptic 26 Pashons.
- Omitted for volume or weak verification: Takla Haymanot's conception (24 Megabit) and the 24 Tir commemoration; Abune Habta Maryam (date found, but his biography could not be verified); the other Nine Saints besides Aregawi and Garima (Pantelewon and Yem'ata were not found in Budge); Simeon Stylites, Ephrem, Cosmas and Damian, the Forty Martyrs and Maximus and Domitius (all confirmed in the Coptic Synaxarium but left out to stay near the requested size).
- Gabriel (Ethiopian, 19 Tahsas and 19 Hamle), Uriel and the native Ethiopian saints are not applied to the Ethiopian or Eritrean Catholic churches, so those churches have no Gabriel day in this file.
- Calendar effect, not an error: before a Gregorian leap year, Coptic 22 Koiak (Gabriel) moves from 31 Dec to 1 Jan, so it has no date in 2027 and two in 2028.

### Main sources
- Coptic Synaxarium, CopticChurch.net: https://copticchurch.net/synaxarium/ (day pages `/synaxarium/<month>_<day>`)
- E. A. Wallis Budge (tr.), The Book of the Saints of the Ethiopian Church (1928), Wikisource: https://en.wikisource.org/wiki/The_Book_of_the_Saints_of_the_Ethiopian_church
- Mahibere Kidusan (EOTC Sunday School Dept.): https://eotcmk.org/e/ (Michael, Gabriel, Takla Haymanot, Gabra Manfas Qeddus, Yared, Arsema)
- EOTC-MA, Order of Calendar: https://www.eotc-ma.com/beliefs-and-origins-order-of-calend
- St Mary EOTC Cathedral, Toronto, services and annual commemorations: https://stmaryeotctoronto.com/services
- Wikipedia: Coptic calendar; Calendar of saints (Orthodox Tewahedo); individual saints' articles (given in each saint's `sources`).

## Saints' days: Armenian, West Syriac and East Syriac rites

Data file: `saints_armenian_syriac.json` (schema of `saints.py`). Checked with `saints_check.py` for 2025, 2026 and 2027: **0 schema problems**.

- Saints (keys): **65**
- Day entries: **90**

### Coverage by church (number of day entries that apply)

| Church | Rite | Entries | Basis of verification |
|---|---|---|---|
| armenian_catholic | armenian | 20 | Armenian calendar applied as instructed; not checked separately |
| armenian_etchmiadzin | armenian | 21 | Armenian Diocese of Georgia (Mother See) multi-year feast pages 2025-2027; St John Armenian Church 2025 and 2026 calendars; Eastern Diocese posts |
| armenian_cilicia | armenian | 21 | as above, plus Western Prelacy (Cilicia) 2026 feasts and Eastern Prelacy 2025 notices |
| armenian_jerusalem | armenian | 21 | same rules in the Julian calendar; not checked against a Jerusalem calendar |
| armenian_constantinople | armenian | 21 | Armenian Apostolic calendar (same sources as Etchmiadzin) |
| maronite | west_syriac | 12 | Maronite Eparchy of Australia (2025), Maronite liturgical norms, Eparchy of Canada saints list, Wikipedia |
| syriac_catholic | west_syriac | 1 | Behnam and Sarah only (Syriac Catholic parish guide; Vatican News 2025) |
| syro_malankara_catholic | west_syriac | 9 | Syro-Malankara Catholic Sacred Lectionary 2025-26 |
| syriac_orthodox | west_syriac | 16 | Syriac Orthodox Resources feast list (Patr. Barsoum) and SOR calendars 2013/2014; Wikipedia |
| malankara_jacobite | west_syriac | 28 | SOR calendars 2013 and 2014 (Malankara usage), SOR feast list, Wikipedia |
| malankara_orthodox | west_syriac | 20 | MOSC Northeast American Diocese feasts list; mosc.in; Wikipedia |
| chaldean_catholic | east_syriac | 13 | Chaldean Patriarchate Calendar 2026 (one year only); rules shared with Syro-Malabar/Assyrian |
| syro_malabar_catholic | east_syriac | 20 | Official Syro-Malabar liturgical calendars 2024-25 (First Set) and 2025-26 (Second Set) |
| assyrian_church_of_the_east | east_syriac | 13 | Assyrian Church of the East, Diocese of Western Europe, calendars 2025 and 2026 |
| ancient_church_of_the_east | east_syriac | 0 | no calendar found - not covered |

### How dates were modelled and verified

- **Armenian**: almost all saints' days are movable. Each rule (offset from Pascha, from the Assumption Sunday or from the Exaltation Sunday, or "first Saturday after a fixed day") was fitted to the dates published for 2025, 2026 and 2027 by the Armenian Diocese of Georgia (armenianchurch.ge, which lists each feast's dates for many years) and cross-checked against independent 2025 and 2026 parish/diocesan lists. All 20 movable Armenian rules (plus the fixed 24 April entry) reproduce the published dates for 2025, 2026 and 2027 (computed with `saints_check.py`).
- **West Syriac**: saints' days are fixed Gregorian dates, except St Ephrem (first Saturday of Great Lent = Pascha -43), the Friday of Confessors (Pascha +5) and St Charbel (third Sunday of July).
- **East Syriac**: the Fridays after Epiphany are modelled as the k-th Friday strictly after 6 January (verified: the Friday after a Friday Epiphany is the next week's Friday, per the 2023 Syro-Malabar calendar). Summer-season (Qaita) Fridays are Pascha +103 (Jacob of Nisibis), +110 (Mari), +131 (Shmoni) and +138 (Shimun bar Sabbae); Mar Addai is Pascha +28; Mar Aba (Assyrian) Pascha -58. All were matched for 2025 and 2026 against the Syro-Malabar and Assyrian calendars, and for 2026 against the Chaldean calendar.

#### Spot check of computed dates (2025 / 2026)

| Church | Commemoration | 2025 | 2026 |
|---|---|---|---|
| armenian_etchmiadzin | St Sarkis the Warrior | 2025-02-15 | 2026-01-31 |
| armenian_etchmiadzin | St Vardan and his Companions (Vardanants) | 2025-02-27 | 2026-02-12 |
| armenian_etchmiadzin | St Gregory the Illuminator | 2025-04-05, 2025-06-21, 2025-07-05 | 2026-03-21, 2026-06-06, 2026-06-20 |
| armenian_etchmiadzin | Sts Sahak and Mesrop | 2025-07-10 | 2026-06-25 |
| armenian_etchmiadzin | The Holy Translators (Targmanchats) | 2025-10-11 | 2026-10-10 |
| armenian_etchmiadzin | Sts Thaddeus and Bartholomew | 2025-11-29 | 2026-11-28 |
| armenian_jerusalem | Sts Thaddeus and Bartholomew | 2025-12-13 | 2026-12-12 |
| syriac_orthodox | St Ephrem the Syrian | 2025-03-08 | 2026-02-28 |
| malankara_jacobite | St Ephrem the Syrian | 2025-03-08 | 2026-02-21 |
| maronite | St Charbel Makhlouf | 2025-07-20 | 2026-07-19 |
| syro_malabar_catholic | St John the Baptist | 2025-01-10 | 2026-01-09 |
| syro_malabar_catholic | The Greek Doctors | 2025-02-07 | 2026-02-06 |
| assyrian_church_of_the_east | St Mar Aba the Great | 2025-02-21 | 2026-02-06 |
| chaldean_catholic | St Jacob of Nisibis | 2025-08-01 | 2026-07-17 |
| syro_malabar_catholic | St Shimun bar Sabbae | 2025-09-05 | 2026-08-21 |

### Omissions and uncertainties

- Armenian St Stephen the Protomartyr and the other late-December commemorations (David and James, Peter and Paul, James and John): their weekday moves irregularly between 23 and 29 December (e.g. Stephen 25 Dec 2025 Thu, 26 Dec 2026 Sat, 25 Dec 2027 Sat); no single base/weekday rule reproduces them, so they are omitted.
- Armenian St Nicholas, St John Chrysostom, St Gregory the Theologian, Constantine and Helen, Sahak Partev alone, Elijah: not added (irregular or single-source dates, or below wall-calendar level).
- Gregory of Narek, Nerses Shnorhali and Mesrop Mashtots have no separate Armenian Apostolic day; they are covered by the October Holy Translators feast (and Mesrop by the June Sahak-and-Mesrop feast). Gregory of Narek's Roman date (27 Feb) is not applied to the Armenian Catholic Church (no source found).
- Armenian Catholic Church: given the Armenian Apostolic calendar of saints (rites=['armenian']) as instructed; not verified against an Armenian Catholic calendar. The Genocide Martyrs (canonised only by the Apostolic Church) are excluded for Armenian Catholics.
- Armenian Patriarchate of Jerusalem (Julian calendar, Julian Easter): rules computed in its own calendar; no Jerusalem Patriarchate calendar was checked.
- Armenian rank choices (major vs saint) are editorial.
- Syriac Catholic Church: only Sts Behnam and Sarah (10 Dec) is sourced; no published Syriac Catholic calendar of saints was found, so other West Syriac saints are not applied to it.
- Syriac Orthodox: St Severus omitted (sources conflict: Barsoum's list gives the Thursday after the Fast of Nineveh, recent calendars 8 Feb, Wikipedia 29 Sep); kept 8 Feb for the Malankara Jacobite and Malankara Orthodox churches only. Jacob Baradaeus, Mark and Andrew are applied only to the Malankara Jacobite and Malankara Orthodox churches, because the supporting calendars are Malankara-usage. Mary Magdalene and Joachim and Anne are applied to those two and the Syro-Malankara Catholic Church. Ignatius of Antioch (20 Dec) is applied to the two Malankara churches and the Maronite Church (Maronite Eparchy of Canada saints list).
- Syriac Orthodox Jacob of Nisibis: SOR list gives 12 May, Wikipedia 15 July; omitted for West Syriac churches.
- Syriac Orthodox Ephrem and Friday of Confessors: rule ('first Saturday of Lent', 'Friday after Easter') from Patr. Barsoum's list and checked in SOR calendars for 2013 and 2014 (Gregorian Easter, Malankara usage); Syriac Orthodox Julian-Easter years not checked against a printed calendar.
- Malankara Orthodox: St Ephrem omitted (its diocesan list gives 24 Feb, contradicting 'first Saturday of Lent'); St Baselios Yeldho omitted for MOSC (date 2/3 Oct or Kanni 19 unclear); St Thomas given 21 Dec (martyrdom) only, as no MOSC source for 3 July was found; Forty Martyrs omitted (13 Mar vs 9 Mar conflict).
- Syro-Malankara Catholic: Ephrem (first Saturday of Lent) checked for 2026 only (2025-26 lectionary) plus the West Syriac rule; Mar Ivanios excluded (not a saint).
- Maronite St Charbel: third Sunday of July per the Maronite Eparchy of Australia and Wikipedia, but the Maronite 'Norms for the Liturgical Year' give 23 July and the Eparchy of Canada list 17 July; the Sunday rule is used and the conflict noted.
- Maronite St Ephrem 28 Jan rests on Wikipedia only.
- Syro-Malabar Syriac Fathers (6th Friday of Denha), Saints of the Syro-Malabar Church (7th Friday) and the Departed (last Friday): kept only in long Epiphany seasons (e.g. 2025, not 2026), so not modelled; Greek Fathers/Stephen/Evangelists Fridays may be rearranged in years with very early Easter (not modelled, noted in the entries).
- Syro-Malabar Peter and Paul on 29 June (an important feast and day of obligation in 2026) not added; only the Denha Friday is given.
- Assyrian Church of the East: Evangelists, Stephen, Greek and Syrian Fathers Fridays omitted (the Assyrian calendar merges them in short seasons: 2025 vs 2026 differ); Mar Mari omitted (Sat 9 Aug 2025 does not follow the Friday rule kept in 2026); Mar Zaia, Qardagh, Sergius and Bacchus, Elijah and others not added.
- Chaldean Catholic: only the 2026 Chaldean Patriarchate calendar was available. Fixed dates rest on it; movable rules (John the Baptist Friday, Confessors, Addai, Jacob of Nisibis, Mari, Shimun bar Sabbae) match it for 2026 and are the same rules verified for 2025 and 2026 in the Syro-Malabar and Assyrian calendars, but were not checked for a second Chaldean year. Peter and Paul, Evangelists, Stephen and Doctors Fridays omitted for Chaldeans.
- Ancient Church of the East: no published calendar found; no saints applied (0 entries).
- Addai and Mari are given separate keys (s_addai_apostle, s_mari_apostle) rather than the canonical s_addai_and_mari, because every source calendar commemorates them on different days.
- Wikipedia gives some different dates (Euphrasia 30 Aug, Mariam Thresia 6 Jun); the official Syro-Malabar calendar dates (29 Aug, 8 Jun) were used.

### Main sources

- Armenian Diocese in Georgia, church calendar (armenianchurch.ge/en/kalendar-prazdnikov), per-feast pages with dates 2020-2030
- St John Armenian Church, 2025 calendar (stjohnarmenianchurch.org/saints-and-feasts/) and 2026 calendar (/liturgicalcalendar2026/) - read via search snippets (site returned HTTP 502 to direct requests)
- Western Prelacy of the Armenian Apostolic Church, 2026 feasts (westernprelacy.org/feasts-and-calendar/) - via search snippets
- Eastern Diocese of the Armenian Church of America (armenianchurch.us) feast articles; Armenian Prelacy (armenianprelacy.org) 2025 notice
- Syriac Orthodox Resources: Feasts list (Patr. Aphrem Barsoum) and calendars 2013 and 2014 (syriacorthodoxresources.org)
- Malankara Orthodox Northeast American Diocese, Feasts & Memorials (neamericandiocese.org/feasts); mosc.in saints pages
- Syro-Malankara Catholic Church, Sacred Lectionary 2025-2026 (mccna.org)
- Maronite Eparchy of Australia, Days of Obligation and Feast Days (2025); Maronite Norms for the Liturgical Year (maronitemusic.org); Maronite Eparchy of Canada saints list (via search snippet)
- Syro-Malabar Major Archiepiscopal Commission for Liturgy, Liturgical Calendars 2024-25 and 2025-26 (syromalabarliturgy.org)
- Assyrian Church of the East, Diocese of Western Europe, Ecclesiastical Calendars 2025 and 2026 (acote.church)
- Chaldean Patriarchate Calendar 2026 (St George Chaldean Parish, Melbourne); Chaldean Diocese of St Thomas the Apostle, USA - liturgical year
- Wikipedia articles for biographies (fetched via the MediaWiki API)

All summaries are original wording. In the JSON, each saint's `sources` support the biography; each day entry's `sources` give the calendar(s) that state that date for that church.

# Relics: where each saint's relics are kept (added 1 December 2026)

Each saint's pop-up now ends with a 'Relics:' line saying where the relics are kept today, with its own source links
(marked r1, r2). The data are the fields `relics`, `relics_status` and `relics_sources` in `saints_data.py`,
compiled in four research tracks (reports below). The wording is original; where a place only claims the relics,
or where the remains are lost, the line says so.

Status of the 281 saints: located 113, divided between several places 36, claimed (disputed or legendary) 63, lost 38, none by nature (angels, Elijah, collective feasts) 26, not found 5 (St Astius of Dyrrachium, St Cyril of Alexandria, St Filipos of Debre Bizen, St John Climacus (of the Ladder), Sts Ghevond and the Priests (Ghevondyants)); for those five no line is shown.

Limits: most statements rest on one source, usually the Wikipedia article on the saint or the shrine, with a
second source (shrine, monastery, diocesan or patriarchal site) for the major shrines; Wikipedia's API was
rate-limited, so some articles were read through web search. Several Coptic and Ethiopian entries rest on church
or hagiographic sources only. Nine Armenian and Syriac 'lost' entries record a historical burial with no present
relic found, rather than proof of destruction. St Charles Lwanga's present resting place after the 2024 return of
relics to Uganda is left unstated, and St Andrew Dung-Lac's skull rests on one diocesan report. Small relics in
many churches are not listed. St John the Apostle's empty tomb at Ephesus is filed as 'lost'.

## Relics research – shared and Coptic/Ethiopian saints (Sky Paschalion)

Companion to `relics_shared_coptic.json`. Keys covered: 79 of 79 input keys (all).

### Counts per status

| status | n |
|---|---|
| located | 19 |
| divided | 13 |
| claimed | 27 |
| lost | 10 |
| none | 8 |
| unknown | 2 |

### Unknown (relics left empty)

- `s_cyril_of_alexandria` – No source located that states where he was buried or where relics are kept today; searches found only a minor relic in a US basilica, not enough to state a location.
- `s_filipos_of_debre_bizen` – Sources on Debre Bizen (Eritrea) describe the monastery and his caves but none states his burial place or relics.

### Claimed (disputed or legendary)

- `s_abreha_and_atsbeha` – Burial in their rock church rests on local tradition only (Wikipedia: 'claimed to be entombed').
- `s_anne_and_joachim` – Medieval relic traditions (Apt, Düren); no historical attestation.
- `s_anthony_great` – Secret grave per Athanasius; French (Saint-Antoine-l'Abbaye vs Arles) and Coptic claims compete.
- `s_barbara` – Historicity of the saint doubted; Kyiv and other relics rest on tradition.
- `s_barnabas` – Tomb found by vision in 478; excavated tombs were empty.
- `s_catherine_of_alexandria` – Sinai relics rest on an alleged c. 800 rediscovery.
- `s_cosmas_and_damian` – Several competing skull claims (Madrid, Munich, formerly Bremen).
- `s_cyricus_and_julitta` – Only an unsourced infobox line and the Auxerre translation story support the French claims.
- `s_ewostatewos` – Burial in Armenia known only from the Synaxarium; site unidentified.
- `s_frumentius` – Enda Abba Salama 'claims' his relics (Encyclopaedia Aethiopica wording).
- `s_george` – Lod tomb is traditional; many rival relic claims.
- `s_holy_innocents` – Multiple churches claim bodies; identification is legendary.
- `s_james_brother_of_the_lord` – Armenian tradition (Jerusalem) vs Western identification with James the Less (Rome).
- `s_james_son_of_alphaeus` – Relics at Santi Apostoli are of 'James the Less'; Byzantine tradition distinguishes the two.
- `s_james_son_of_zebedee` – Compostela discovery is a 9th-century legend; head claimed in Jerusalem.
- `s_john_the_baptist` – Head claimed by three sites, right hand by two; Coptic claim at St Macarius.
- `s_lalibela` – Tomb at Bete Golgotha rests on local tradition and is not open.
- `s_libanos` – Identification of his body among Debre Libanos (Ham) mummies is oral tradition.
- `s_marina_of_antioch` – Hand in Cairo and Montefiascone relics are traditional; Eastern/Western identities merged.
- `s_mary_magdalene` – Saint-Maximin skull found in 1279; Vézelay held a rival claim.
- `s_mary_of_egypt` – Scattered relics of a legendary figure.
- `s_matthias` – Helena translation story; Georgian (Gonio) rival claim.
- `s_mercurius` – Coptic tradition of a partial translation from Caesarea.
- `s_paul_first_hermit` – Coptic monastery tradition vs Western relics (Ravenna).
- `s_polycarp` – Body burned at martyrdom; Roman relics attributed.
- `s_samuel_of_waldebba` – Burial and translation known only through hagiographic tradition ('reportedly').
- `s_thaddaeus_apostle` – Armenian (Iran) and Western (St Peter's, as Jude) claims differ.

### Lost

- `s_dioscorus`
- `s_ephrem`
- `s_forty_martyrs_of_sebaste`
- `s_pachomius`
- `s_peter_seal_of_martyrs`
- `s_sergius_and_bacchus`
- `s_severus_of_antioch`
- `s_shenoute`
- `s_simeon_stylites`
- `s_yared`

### Judgement calls worth reviewing

- `s_aregawi`, `s_garima`: marked **none** because Ethiopian tradition says each was taken up / vanished; for Garima the EOTC source also notes that 'some say' he died, so no tomb claim was found rather than positively excluded.
- `s_yared`, `s_shenoute`, `s_peter_seal_of_martyrs`, `s_dioscorus`, `s_pachomius`, `s_severus_of_antioch`: burial place recorded in sources but no surviving grave or relic identified, so **lost** rather than unknown.
- `s_kyrillos_vi`: translation date given as November 1972 (monastery and EOTC/Coptic sources); English Wikipedia says November 1971.
- `s_arsema` uses the Armenian shrine of Hripsime (Vagharshapat); the Ethiopian churches of Arsema on Lake Tana are dedications, not relic sites.
- Archangels (Gabriel, Michael, Raphael, Uriel) and Elijah: **none**; no sources attached for three archangels (allowed for 'none').
- Ignatius, Philip, Matthew, Josaphat: marked **located** where a single church is the accepted resting place (Philip's empty Hierapolis tomb noted).

### Main sources

- English Wikipedia articles on each saint (fetched via the MediaWiki API, relics/veneration sections), plus articles on the shrines (Monastery of St Mina, St Macarius, St Pishoy, Debre Libanos, Saint Hripsime Church, Saint Mark's relics).
- Coptic: copticchurch.net Synaxarium pages, copticorthodox.church (St Mina Monastery), kellia.org Synaxarium, stmina-monastery.org, OrthodoxWiki, Coptic Encyclopedia (Claremont CCDL) on the Enaton.
- Ethiopian/Eritrean: eotcmk.org (Mahibere Kidusan), english.eritreantewahdo.org, Encyclopaedia Aethiopica entries via habeshahistory.com and sewasew.com, Dictionary of African Christian Biography, Princeton UP (Belcher & Kleiner, Walatta Petros).
- Western/Byzantine: Catholic Encyclopedia (newadvent.org), johnsanidopoulos.com (relic surveys), Vatican Jubilee 2025 site (San Clemente), saintsinrome.com, Biblical Archaeology Society, CNEWA.

### Limits

- Wikipedia rate-limited bulk fetching; 75 of 79 article wikitexts were retrieved via the API. Not retrieved: `s_abraam_of_fayoum`, `s_gabra_manfas_qeddus`, `s_john_the_short`, `s_libanos` (Abuna Libanos has no article); these were covered by web search results, including the Wikipedia pages where they exist.
- Many Coptic/Ethiopian statements rest on church or tradition sources, not scholarly verification; wording reflects this ('tradition', 'claims').
- Each 'relics' text was written fresh (not copied) and checked: ≤260 characters, ≤2 sentences, does not begin with 'Relics'.

## Relics of Latin-track saints (Sky Paschalion)

File: relics_latin.json — 76 keys (all input keys covered). Researched December 2026.

### Counts per status

| status | n |
|---|---|
| located | 39 |
| divided | 14 |
| claimed | 15 |
| lost | 7 |
| none | 1 |
| unknown | 0 |

### Unknown

None. Every saint had at least one usable source.

### Claimed (disputed or traditional)

- `s_beheading_of_john_the_baptist` (Beheading of St John the Baptist): Head claimed by three sites (Damascus, Rome, Amiens); body tradition at Sebastia.
- `s_benedict` (St Benedict): Montecassino and Fleury (Saint-Benoît-sur-Loire) both claim the body.
- `s_blaise` (St Blaise): Multiple competing claims (Dubrovnik, Maratea and many others); authenticity uncertain.
- `s_chair_of_peter` (Chair of St Peter): Object relic; the chair in Bernini's Cathedra is largely a 9th-century throne.
- `s_cornelius_and_cyprian` (Sts Cornelius and Cyprian): Medieval translations claimed by Kornelimünster and several French/Italian cities.
- `s_jerome` (St Jerome): Translation from Bethlehem to Santa Maria Maggiore is traditional; location inside the basilica uncertain.
- `s_john_damascene` (St John Damascene): Tomb shown at Mar Saba; reported 14th-century move to Constantinople.
- `s_juan_diego` (St Juan Diego Cuauhtlatoatzin): Burial at the first Tepeyac chapel rests on tradition; no identified remains.
- `s_justin_martyr` (St Justin Martyr): Sacrofano, Malta and Annapolis claims.
- `s_martha_mary_and_lazarus` (Sts Martha, Mary and Lazarus): Provençal (Tarascon) and Cypriot (Larnaca) traditions; Mary of Bethany has no distinct claim found.
- `s_patrick` (St Patrick): Downpatrick grave is traditional and unproven; Saul also named.
- `s_perpetua_and_felicity` (Sts Perpetua and Felicity): Original tomb site at Carthage is a ruin; Vierzon claims relics of Perpetua.
- `s_scholastica` (St Scholastica): Montecassino and Le Mans both claim the relics.
- `s_simon_and_jude` (Sts Simon and Jude): St Peter's altar of St Joseph by Roman tradition; Toulouse, Reims and Qareh Kelisa also claim.
- `s_timothy_and_titus` (Sts Timothy and Titus): Termoli claim for Timothy (1945 rediscovery); Titus's skull at Heraklion rests on tradition.

### Lost

- `s_bonaventure` (St Bonaventure): His body in Lyon, France, is lost: his incorrupt head was hidden and lost during the French Revolution; an arm and hand survive in the parish church of San Nicola, Bagnoregio, Italy.
- `s_gregory_of_narek` (St Gregory of Narek): His mausoleum at Narek monastery near Lake Van, Turkey, was destroyed in the mid-20th century after the monastery was abandoned; one relic is kept in the treasury of Holy Etchmiadzin, Armenia.
- `s_irenaeus` (St Irenaeus): His tomb in the Church of Saint-Irénée, Lyon, France, was devastated by Huguenots in 1562; several relics said to be his are kept in churches of Lyon.
- `s_john_henry_newman` (St John Henry Newman): No bones were found when his grave at the Oratory cemetery, Rednal, Birmingham, England, was opened in 2008; the Birmingham Oratory is his principal shrine.
- `s_maximilian_kolbe` (St Maximilian Kolbe): His body was cremated at Auschwitz, Poland, on 15 August 1941; hair relics and personal effects are kept at the friary of Niepokalanów, Poland.
- `s_teresa_benedicta_of_the_cross` (St Teresa Benedicta of the Cross (Edith Stein)): She was murdered at Auschwitz-Birkenau, Poland, in August 1942 and no remains survive; secondary relics, such as a piece of her robe, are kept elsewhere, e.g. Cologne Cathedral.
- `s_thomas_becket` (St Thomas Becket): His shrine in Canterbury Cathedral, England (UK), was destroyed in 1538 on Henry VIII's orders, and his bones were destroyed with it.

### Points to note

- `s_charles_lwanga_and_companions`: the bones of Charles Lwanga were brought from Rome (Missionaries of Africa) to Uganda in September 2024. Some sources call this a temporary loan for an exhibition, others a return, so the entry does not say where they are kept now.
- `s_andrew_dung_lac_and_companions`: the location of Andrew Dũng-Lạc's skull (St Joseph's Cathedral, Hanoi) comes from a single diocesan news page, so it is worded as 'reported'.
- `s_bernard_of_clairvaux` and `s_martin_of_tours` are marked 'located' because the surviving relics are at a known place (Troyes; Tours), although most of the original remains were destroyed (in the French Revolution; by the Huguenots in 1562).
- `s_guardian_angels` is 'none' (no bodily relics).

### Main sources

- English Wikipedia articles on each saint (sections on relics, veneration and legacy, and the infobox shrine fields), read as wikitext through the MediaWiki raw endpoint.
- Catholic Bishops' Conference of Korea (cbck.or.kr) and korea.net (Korean martyrs); Missions Étrangères de Paris (missionsetrangeres.com) (Vietnamese martyrs).
- Governorate of Vatican City State (vaticanstate.va) (Agatha, Catania); Japan Tourism Agency multilingual database (mlit.go.jp) and Instituto Cultural de Macau (icm.gov.mo) (Nagasaki martyrs).
- The Independent (Uganda) and Mill Hill Missionaries (Uganda martyrs, 2024); Schaff-Herzog Encyclopedia on CCEL (John Damascene); Acta Sanctorum (Scholastica, Le Mans); studies of Jerome's cult (hunghist.org).

## Relics of Byzantine-rite saints: report

Companion to relics_byzantine.json (80 keys, Byzantine track of Sky Paschalion). Each entry gives the present (2026) location of the body or principal relics, a status, and supporting URLs. Relic texts are original wording, at most 260 characters.

### Counts per status

| status | n |
|---|---|
| located | 35 |
| divided | 4 |
| claimed | 17 |
| lost | 11 |
| none | 11 |
| unknown | 2 |
| **total** | 80 |

### Unknown (relics left empty)

- `s_astius` (St Astius of Dyrrachium): No reliable source names a present resting place; only a tourist page mentions an unspecified 'relic portion' in the modern Durrës cathedral.
- `s_john_climacus` (St John Climacus (of the Ladder)): Only an unreliable aggregator site places his relics at St Catherine's, Sinai; no monastery, scholarly or encyclopaedic source confirms it.

### Claimed (disputed or traditional attribution)

- `s_anthony_of_kyiv` (St Anthony of the Kyiv Caves): Relics never found; only tradition places him hidden in the Near Caves.
- `s_constantine_and_helen` (Sts Constantine and Helen): Constantine's tomb lost; Helen's remains claimed by Santa Maria in Aracoeli among others.
- `s_david_builder` (St David the Builder): Gelati tombstone attribution is traditional, not proven.
- `s_epiphanius_of_salamis` (St Epiphanius of Cyprus): Body taken to Constantinople and lost; Kykkos skull is a claim.
- `s_gregory_of_nyssa` (St Gregory of Nyssa): Competing claims (Athens head, St Peter's Rome, others).
- `s_john_baptist` (St John the Baptist (the Forerunner)): Several places claim the head; right hand claimed by Cetinje.
- `s_john_of_kronstadt` (St John of Kronstadt): Tomb never opened; whether remains are still there is uncertain.
- `s_jude_apostle` (St Jude the Apostle, brother of the Lord): Competing claims: St Peter's Rome, Toulouse, Armenian tradition.
- `s_lazarus_of_bethany` (St Lazarus of Bethany (the Four-days dead)): Larnaca remains identified as his after 1972; main body lost after 1204.
- `s_marina` (St Marina (Margaret) the Great-martyr): Competing claims: Vatopedi hand, Montefiascone, Athens.
- `s_maximus_confessor` (St Maximus the Confessor): Tsageri identification rests on tradition plus a 2010 excavation.
- `s_paraskevi` (St Paraskevi of Rome): Skull at Petraki and body at Pounta rest on tradition.
- `s_sergius_and_herman_valaam` (Sts Sergius and Herman of Valaam): Relics unopened; identification rests on monastic tradition.
- `s_simon_zealot` (St Simon the Zealot): Competing claims: St Peter's Rome, Toulouse, Abkhazia.
- `s_tamar_of_georgia` (St Tamar, Queen of Georgia): Burial place unknown; Gelati and Holy Land traditions.
- `s_thecla` (St Thecla): Two traditional tomb sites (Meryemlik, Maaloula) plus Western claims.
- `s_theodore_tyro` (St Theodore the Recruit (Tyron)): Brindisi body and Gaeta head are medieval claims.

### Lost

- `s_boris_and_gleb` (Sts Boris and Gleb)
- `s_boris_of_bulgaria` (St Tsar Boris-Michael of Bulgaria)
- `s_euthymius_great` (St Euthymius the Great)
- `s_gorazd_of_prague` (St Gorazd of Prague)
- `s_john_of_damascus` (St John of Damascus)
- `s_olga_of_kyiv` (St Olga of Kyiv)
- `s_porphyrios` (St Porphyrios of Kafsokalyvia)
- `s_romanos_melodist` (St Romanos the Melodist)
- `s_sava_of_serbia` (St Sava of Serbia)
- `s_theodosius_cenobiarch` (St Theodosius the Cenobiarch)
- `s_theodosius_of_kyiv` (St Theodosius of the Kyiv Caves)

### Notes for integration

- `none` is used for the 11 collective commemorations (councils, synaxes, Myrrhbearers, Twelve Apostles, Three Hierarchs, New Martyrs, Seven Saints). Their texts briefly point to where the individual saints' relics lie. 4 of them carry no source URL.
- 20th-century moves are recorded: Alexander Nevsky (returned 1989), Seraphim of Sarov (Diveyevo 1991), Tikhon (found 1992), Innocent (uncovered 1994), Gabriel of Białystok (from Grodno 1992), Prince Lazar (Ravanica 1989), Demetrius of Thessalonica (returned from Italy 1978/1980), Sabbas (returned from Venice 1965), Clement of Ohrid (Plaošnik 2002), Theodore Romzha (enshrined 2003), Maxim Sandovich (Gorlice 2007). Brâncoveanu's sons Ștefan and Matei: relics uncovered at St George the New in March 2026 (OrthoChristian report).
- Several sources are pilgrim blogs (notably johnsanidopoulos.com and orthochristian.com). Where possible they are paired with Wikipedia or official monastery or patriarchate pages. Aggregator sites such as livesofthesaintscalendar.com were not used.
- Wikipedia's API rate-limited bulk fetching (HTTP 429). Articles were fetched in batches, and 16 article titles could not be fetched that way; those saints were checked by web search instead.

### Main sources (domain: number of citations)

- en.wikipedia.org: 62
- www.johnsanidopoulos.com: 15
- orthochristian.com: 12
- orthodoxwiki.org: 5
- www.oca.org: 5
- obitel-minsk.org: 3
- basilica.ro: 3
- www.vaticanstate.va: 3
- www.sttikhonsmonastery.org: 2
- www.newworldencyclopedia.org: 2
- muzejohrid.mk: 2
- www.mystagogyresourcecenter.com: 2
- www.regionsaris.sk: 2
- www.hermitagemuseum.org: 1
- www.macedonian-heritage.gr: 1

## Relics research: Armenian, West Syriac and East Syriac track

Keys covered: 46 of 46 (all input keys).

### Counts per status

| Status | Count |
|---|---|
| located | 20 |
| divided | 5 |
| claimed | 4 |
| lost | 9 |
| none | 7 |
| unknown | 1 |

### Unknown keys

- s_ghevond_priests (Sts Ghevond and the Priests (Ghevondyants)): Sources say only that a Christian named Khuzik coffined the bodies in Persia (454); no record of where they lie today.

### Claimed keys

- s_mari_apostle (St Mari the Apostle): Burial at Dayr Qunni rests on the legendary Acts of Mari; no modern relic record found.
- s_shmoni_and_her_sons (St Shmoni and her Seven Sons): Antioch, Cologne (St Andreas) and Rome (San Pietro in Vincoli) all claim the Maccabean martyrs' relics.
- s_shushanik (St Shushanik): Metekhi Church tradition (6th-c. translation from Tsurtavi) is not supported by early sources (Caucasus Journal of Social Sciences study).
- s_tiridates_ashkhen_khosrovidukht (Sts Tiridates, Ashkhen and Khosrovidukht): Graves at Tordan are attested only by later tradition; Kemah is an alternative tradition; church abandoned since 1915.

### Notes on judgement calls

- Gregory the Illuminator: right-arm relics are held both at Holy Etchmiadzin and at the Catholicosate of Cilicia in Antelias (the Armenian Patriarchates of Jerusalem and Constantinople also claim right-arm relics, per Wikipedia); entered as 'divided'.
- Kuriakose Elias Chavara: the Syro-Malabar Church and CMI sites state his remains were moved to Mannanam in 1889; the Koonammavu parish disputes this. Entered as 'located' at Mannanam, with the dispute noted.
- 'lost' is used where a historical burial is documented but the site is ruined, unidentified, or has no present relic record (Addai, Barsoum, Isaac the Syrian, Jacob Baradaeus, John Maron, Mar Aba, Narsai, Nerses the Great, Shimun bar Sabbae). The wording says 'no surviving relics are recorded' rather than asserting destruction.
- Collective feasts (Four Evangelists, Holy Confessors, Greek Doctors, Holy Translators, Vardanants, Armenian Genocide martyrs) and the Archangels are 'none'.

### Main sources

- Wikipedia articles for each saint and shrine (MediaWiki API wikitext), e.g. Gregory the Illuminator, Saint Hripsime Church, Jacob of Nisibis, Behnam, Sarah and the Forty Martyrs, Mor Gabriel Monastery, Mor Bar Sauma Monastery.
- Armenian Church sites: armenianchurch.org (Mother See of Holy Etchmiadzin), armenianorthodoxchurch.org (Catholicosate of Cilicia), armenianchurch.us, armenianprelacy.org.
- Syriac Orthodox and Malankara: syriacorthodoxresources.org (Manjinikkara), syriacpatriarchate.org (Jacob of Serugh encyclical), Syriac Heritage Project, syriaca.org.
- Maronite and Syro-Malabar: rafqa.com, EWTN (Nimatullah), destinationlebanon.gov.lb (Kfarhay), syromalabarchurch.in, saintchavara.org, irinjalakudadiocese.com, chfsisters.com.
- Scholarly and heritage records: Cult of Saints in Late Antiquity database (Oxford, Shimun bar Sabbae), Caucasus Journal of Social Sciences (Shushanik burial), French Ministry of Culture and Fraternité en Irak (Mar Behnam rebuilding).

### Limitations

- The Wikipedia API rate-limited some requests; those pages were re-fetched or replaced by web searches. Status reflects sources found within a few minutes per saint; second-source checks were done for the major shrines but not for every entry.
