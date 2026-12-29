# Hero reel: sources and credits (repo-internal)

The homepage hero reel (`client/public/billboard-slots-reel.mp4`, `.webm`, poster `billboard-slots-reel-poster.jpg`) is built from free stock footage under the Pexels License (https://www.pexels.com/license/): free to use and modify, no attribution required. Credited here anyway.

| # | Scene | Placed brand | Source | Licence |
|---|-------|--------------|--------|---------|
| 1 | Creator filming a vlog on the sofa | Coca-Cola can | https://www.pexels.com/video/a-man-talking-while-recording-himself-6617459/ | Pexels License |
| 2 | Dumbbell rows in a gym | Nike duffel bag | https://www.pexels.com/video/man-working-out-at-the-gym-7187392/ | Pexels License |
| 3 | Home cook at the stove | Starbucks cup | https://www.pexels.com/video/a-woman-cooking-in-the-kitchen-8051336/ | Pexels License |
| 4 | Unboxing at a table | Huawei Watch and box | https://www.pexels.com/video/a-woman-making-a-vlog-7514348/ | Pexels License |
| 5 | Gamer at a PC setup | Red Bull can | https://www.pexels.com/video/man-playing-video-games-9070184/ | Pexels License |

## How the placements were made

- Each product was added to a keyframe of the source clip with the xAI image edit API (grok-imagine-image-2.0).
- Scene 1 was then animated from the edited keyframe with xAI image-to-video (grok-imagine-video-1.5, 1080p).
- Scenes 2, 3 and 5 composite the edited product region back onto the real footage. The patch is tracked to the camera with OpenCV optical flow (`comp.py`).
- Scene 4 is the edited keyframe with a slow push-in.
- `assemble.py` crossfades the scenes and blends the end into the start, so the loop is seamless.

Brands shown are demo placements only. They are not affiliated with Billboard Slots, and the site says so under the reel.

## Homepage billboard reel: Ice Bucket Challenge video (repo-internal)

| Video | Placed brand | Source | Licence |
|-------|--------------|--------|---------|
| Matt Damon Takes the ALSA Ice Bucket Challenge! (Water.org, 2014), full length 114.5 s, vertical | adidas Originals (shown in the homepage top-bar advert link, not burned into the video) | https://commons.wikimedia.org/wiki/File:Matt_Damon_Takes_the_ALSA_Ice_Bucket_Challenge!.webm (original: https://www.youtube.com/watch?v=DlGhuud-s4w) | CC BY 3.0, https://creativecommons.org/licenses/by/3.0, credit Matt Damon / Water.org |

Changes: scaled from 384x684 to 720x1280, audio raised by 3 dB. No badge is burned in, because the homepage shows its one advert in the top bar. adidas is a demo placement and is not affiliated with Billboard Slots, Water.org or Matt Damon.

## Homepage rotation: 10 portrait videos added 2026-12-28 (repo-internal)

All ten are native vertical (source 1080x1920 or 720x1280, 9:16), checked frame by frame for letterbox, pillarbox and landscape sections, and carry an audible audio track. Each was scaled to 720x1280 H.264 with AAC audio. The macaw clip's audio was raised by 8 dB. No badge or credit is burned in; the homepage shows its one advert in the top bar. Brands named in the rotation entries are demo placements and are not affiliated with Billboard Slots or with the video authors.

| # | Rotation id | Video | Source | Author | Licence |
|---|-------------|-------|--------|--------|---------|
| 1 | seagulls-pier39 | Seagull and pigeons eating bread (Pier 39, San Francisco) | https://commons.wikimedia.org/wiki/File:Seagull_and_pigeons_eating_bread.webm | Atomicdragon136 | CC BY 3.0, https://creativecommons.org/licenses/by/3.0 |
| 2 | creme-brulee | Crème brûlée | https://commons.wikimedia.org/wiki/File:Cr%C3%A8me_br%C3%BBl%C3%A9e.webm | Matt morphy | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 3 | cart-conveyor | My shopping cart conveyor experience (Markham, Ontario) | https://commons.wikimedia.org/wiki/File:My_shopping_cart_conveyor_experience.webm | Some Gadget Geek | CC BY-SA 3.0, https://creativecommons.org/licenses/by-sa/3.0 |
| 4 | ghana-weaving | Traditional Costume (woman weaving a northern smock fabric, Ghana) | https://commons.wikimedia.org/wiki/File:Traditional_Costume.webm | Mwintirew | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 5 | flamingos-eclipse | Flamingos at Disney's Animal Kingdom Lodge (35884577204) | https://commons.wikimedia.org/wiki/File:Flamingos_at_Disney%27s_Animal_Kingdom_Lodge_(35884577204).webm (original: https://www.flickr.com/photos/127662106@N04/35884577204/) | Flickr user 127662106@N04 (Elisfkc) | CC BY-SA 2.0, https://creativecommons.org/licenses/by-sa/2.0 |
| 6 | macaw-peanut | Blue and yellow macaw eating a peanut | https://commons.wikimedia.org/wiki/File:Blue_and_yellow_macaw_eating_a_peanut.webm | Grendelkhan | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 7 | trdelnik-prague | CZE – Mittelböhmen — Prag — Oblast 1 (Trdelník production) 2024-01-25 Mattes | https://commons.wikimedia.org/wiki/File:CZE_%E2%80%93_Mittelb%C3%B6hmen_%E2%80%94_Prag_%E2%80%94_Oblast_1_(Trdeln%C3%ADk_production)_2024-01-25_Mattes.ogv | Mateus2019 (Mattes) | CC BY 3.0 DE, https://creativecommons.org/licenses/by/3.0/de/deed.en |
| 8 | texas-guard-harvey | Texas National Guard (36424713290)-video (Hurricane Harvey, 2017) | https://commons.wikimedia.org/wiki/File:Texas_National_Guard_(36424713290)-video.webm (original: https://www.flickr.com/photos/thenationalguard/36424713290/) | Sgt. Samuel DeLeon, Texas National Guard | Public domain (work of the US National Guard, PD-USGov-National Guard) |
| 9 | canary-singing | Canari (Serinus), a canary singing in Issy-les-Moulineaux | https://commons.wikimedia.org/wiki/File:Canari_(Serinus).ogv | Gzen92 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 10 | leinewelle-surf | Hannover-Leinewelle-1-Asio (river surfing on the Leinewelle, Hanover) | https://commons.wikimedia.org/wiki/File:Hannover-Leinewelle-1-Asio.webm | Asio otus | CC BY-SA 3.0, https://creativecommons.org/licenses/by-sa/3.0 |

Candidates rejected for this batch: NASA SVS vertical clips whose SVS page credits commercial music (for example SVS14984 JWST, which credits Universal Production Music, SVS14800, SVS15115, SVS14792, SVS14312, SVS14923); clips with letterbox, pillarbox or blurred-bar sections or landscape inserts (several NASA SVS verticals, USCG Shorts "Making a splash!", "Rescue of 4 Canadians from capsized catamaran", "A rescue on New Year's Day!", "An unexpected stowaway!", VOA "Behind-the-Scenes ... She Has a Spike!"); clips with no or near-silent audio (for example several USCG shorts, NASA Crew-13 launch, snowfall and waterfall clips).

## Homepage rotation: 10 more portrait videos added 2026-12-28 (second batch, repo-internal)

All ten are native vertical 9:16 (or taller, scaled without bars), checked frame by frame for letterbox, pillarbox, blurred bars, split-screen and landscape sections, and carry an audible audio track. Each was scaled to 720x1280 H.264 with AAC audio. No badge or credit is burned in. Brands named in the rotation entries are demo placements and are not affiliated with Billboard Slots or with the video authors. earthset-nikon stays in the rotation.

| # | Rotation id | Video | Source | Author | Licence |
|---|-------------|-------|--------|--------|---------|
| 1 | pool-backflips | Backflips into pool from 3 metres (vertical video) | https://commons.wikimedia.org/wiki/File:Backflips_into_pool_from_3_metres_(vertical_video).webm | PoseidonSports | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 2 | aabhon-roast | Aabhon - traditional Sindhi cuisine | https://commons.wikimedia.org/wiki/File:Aabhon_-_traditional_Sindhi_cuisine.webm | JogiAsad | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 3 | ghana-bicycle | A young girl riding a bicycle while carrying a load | https://commons.wikimedia.org/wiki/File:A_young_girl_riding_a_bicycle_while_carrying_a_load.webm | Musahfm | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 4 | javan-rusa-deer | Cervo-de-timor - Rusa timorensis - Caiuá 2023 | https://commons.wikimedia.org/wiki/File:Cervo-de-timor_-_Rusa_timorensis_-_Caiu%C3%A1_2023.webm | Bruno Arcangelo | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 5 | fallas-parade | Bellezas del foc en la mascletà del día 18 de marzo del 23 | https://commons.wikimedia.org/wiki/File:Bellezas_del_foc_en_la_masclet%C3%A0_del_d%C3%ADa_18_de_marzo_del_23.webm | 19Tarrestnom65 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 6 | sturgeon-mill-blacksmith | Sturgeon's Mill - August 2025 - Sarah Stierch 42 | https://commons.wikimedia.org/wiki/File:Sturgeon%27s_Mill_-_August_2025_-_Sarah_Stierch_42.webm | Sarah Stierch (Missvain) | CC0, https://creativecommons.org/publicdomain/zero/1.0/ |
| 7 | tunisian-sandwich | Tunisian fastfood | https://commons.wikimedia.org/wiki/File:Tunisian_fastfood.ogv | Fizwizviz | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 8 | vta-light-rail | VTA light rail arriving at Hamilton station | https://commons.wikimedia.org/wiki/File:VTA_light_rail_arriving_at_Hamilton_station.webm | Grendelkhan | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 9 | eurasia-tunnel | Avrasya Tüneli, Kumkapı'dan giriş IMG 4205 | https://commons.wikimedia.org/wiki/File:Avrasya_T%C3%BCneli,_Kumkap%C4%B1%27dan_giri%C5%9F_IMG_4205.ogv | VikiPicture | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 10 | aulos-carnuntum | Aulos 001 (aulos performance at the Carnuntum gladiator festival, 2015) | https://commons.wikimedia.org/wiki/File:Aulos_001.ogv | MatthiasKabel | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |

Rejected for this batch: "Cooking Boodog - 1" (shows an animal carcass being butchered), "The woman is converting Cotton to tread in the northern Ghana" (bar at the top), clips with no audio or near-silent audio (Cat yawning in slow motion, Nutcracker Opens a Hazelnut, Traditional Tea Making, Baby bird, oystercatcher hatching clips, Cooking Squilla mantis), and "Aankomst Hondekop" (1080x2336, much taller than 9:16).

## Homepage rotation: 10 more portrait videos added 2026-12-28 (third batch, repo-internal)

All ten are native vertical 9:16, checked frame by frame for letterbox, pillarbox, blurred bars, split-screen and landscape sections, and carry an audible audio track with no silent stretches of 1.5 s or more. Each was scaled to 720x1280 H.264 with AAC audio. No badge or credit is burned in. Brands named in the rotation entries are demo placements and are not affiliated with Billboard Slots or with the video authors. All 28 earlier rotation videos, including earthset-nikon, stay in place.

| # | Rotation id | Video | Source | Author | Licence |
|---|-------------|-------|--------|--------|---------|
| 1 | giant-panda-bamboo | Giant panda eating bamboo | https://commons.wikimedia.org/wiki/File:Giant_panda_eating_bamboo.ogv | Pauloleong2002 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 2 | moon-jellyfish | Moon jellyfish at National Aquarium (Baltimore) | https://commons.wikimedia.org/wiki/File:Moon_jellyfish_at_National_Aquarium.webm | Sdkb | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 3 | lavash-tonir | Kuirado de lavaŝo en kartvela tandiro 01 (lavash baked in a tonir, Armenia) | https://commons.wikimedia.org/wiki/File:Kuirado_de_lava%C5%9Do_en_kartvela_tandiro_01.webm | RG72 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 4 | fufu-pounding | Pounding of fufu in Northern Ghana | https://commons.wikimedia.org/wiki/File:Pounding_of_fufu_in_Northern_Ghana.webm | Sir Amugi | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 5 | holika-bonfire | Holika Dahan 2023 Holi bonfire on Holi eve in Delhi | https://commons.wikimedia.org/wiki/File:Holika_Dahan_2023_Holi_bonfire_on_Holi_eve_in_Delhi.webm | Sumita Roy Dutta | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 6 | handicraft-horse | Handicraft horse making for god by old man | https://commons.wikimedia.org/wiki/File:Handicraft_horse_making_for_god_by_old_man.webm | Manishontop02 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 7 | liliputbahn-steam | Dampflok Liliputbahn, Wien, Prater Hauptbahnhof, 18.09.2015 | https://commons.wikimedia.org/wiki/File:Dampflok_Liliputbahn,_Wien,_Prater_Hauptbahnhof,_18.09.2015-4ReWH0lhyWc.webm | Schwebebalken | CC BY 3.0, https://creativecommons.org/licenses/by/3.0 |
| 8 | capitol-corridor-river | Capitol Corridor over Sacramento River - Sarah Stierch - July 2025 | https://commons.wikimedia.org/wiki/File:Capitol_Corridor_over_Sacramento_River_-_Sarah_Stierch_-_July_2025.webm | Sarah Stierch (Missvain) | CC0, https://creativecommons.org/publicdomain/zero/1.0/ |
| 9 | eurostar-brussels | Eurostar arriving to Bruxelles Midi 171748 1 | https://commons.wikimedia.org/wiki/File:Eurostar_arriving_to_Bruxelles_Midi_171748_1.webm | Quahadi | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 |
| 10 | indianapolis-flamingos | Phoenicopterus ruber in the Indianapolis Zoo - June 2022 - Sarah Stierch 04 | https://commons.wikimedia.org/wiki/File:Phoenicopterus_ruber_in_the_Indianapolis_Zoo_-_June_2022_-_Sarah_Stierch_04.webm | Sarah Stierch (Missvain) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0 |

Rejected for this batch: "Making of Akara Bean cake" (dark strips at the left edge in several sections), "A Indian WDG-4 spotted heading south at Dum Dum Junction" (dark band at the bottom in places), clips with no audio or near-silent audio (Iguazú falls, koala, Mechanical Ground Fireworks, Midsommarstång, Nile perch net making, brown sugar, oil palm pounding), and near-silent animal clips (lace monitor, night heron, woodpecker).

## Queue order: newest videos play first (2026-12-28)

Default for every new set of videos: newly added videos go at the front of the homepage queue, so the newest set plays first. The third batch (giant-panda-bamboo through indianapolis-flamingos) was moved to positions 1-10 of `videoRotation`, followed by the previous 28 in their existing order, starting with earthset-nikon. The newest set is marked `"newestSet": true`. On a normal homepage visit, saved winner ads are placed right after the newest set instead of in front of it; they are not deleted. A preview link opened on purpose still shows its preview ad first, unless it is PumpStreams. When adding videos later, put them at the front, give them `"newestSet": true`, and remove that flag from the previous newest set.

## Homepage rotation: 10 high-resolution portrait videos added 2026-12-28 (fourth batch, repo-internal)

All ten are native vertical 4K portrait sources (2160x3840), checked for letterbox, pillarbox and landscape sections, and carry an audible audio track. Each was scaled down to 1080x1920 H.264 with AAC audio; none was upscaled. No badge or credit is burned in. Brands named in the rotation entries are demo placements and are not affiliated with Billboard Slots or with the video authors. They are placed at the front of `videoRotation` and marked `newestSet: true`; the flag was removed from the previous newest set. The earlier 38 rotation videos stay in place after them.

| # | Rotation id | Video | Source | Author | Licence | Source resolution |
|---|-------------|-------|--------|--------|---------|-------------------|
| 1 | tightrope-walking | Traditional tightrope walking | https://commons.wikimedia.org/wiki/File:Traditional_tightrope_walking.webm | Avetisyan Ani | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 2 | banderilla-horses | Jinetes y caballos al final del desfile del 16 de Septiembre en Banderilla | https://commons.wikimedia.org/wiki/File:Jinetes_y_caballos_al_final_del_desfile_del_16_de_Septiembre_en_Banderilla.webm | Koffermejia | CC0, https://creativecommons.org/publicdomain/zero/1.0/ | 2160x3840 |
| 3 | karakol-ski-flag | Спуск на лыжах в национальном кыргызском костюме Дианы Войт на горнолыжной базе Каракол | https://commons.wikimedia.org/wiki/File:%D0%A1%D0%BF%D1%83%D1%81%D0%BA_%D0%BD%D0%B0_%D0%BB%D1%8B%D0%B6%D0%B0%D1%85_%D0%B2_%D0%BD%D0%B0%D1%86%D0%B8%D0%BE%D0%BD%D0%B0%D0%BB%D1%8C%D0%BD%D0%BE%D0%BC_%D0%BA%D1%8B%D1%80%D0%B3%D1%8B%D0%B7%D1%81%D0%BA%D0%BE%D0%BC_%D0%BA%D0%BE%D1%81%D1%82%D1%8E%D0%BC%D0%B5_%D0%94%D0%B8%D0%B0%D0%BD%D1%8B_%D0%92%D0%BE%D0%B9%D1%82_%D0%BD%D0%B0_%D0%B3%D0%BE%D1%80%D0%BD%D0%BE%D0%BB%D1%8B%D0%B6%D0%BD%D0%BE%D0%B9_%D0%B1%D0%B0%D0%B7%D0%B5_%D0%9A%D0%B0%D1%80%D0%B0%D0%BA%D0%BE%D0%BB.webm | NikolaiVoit | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 4 | carnival-alto-tio-diego | Inicio carnaval alto tio diego | https://commons.wikimedia.org/wiki/File:Inicio_carnaval_alto_tio_diego.webm | Koffermejia | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 5 | fandango-bamba | Fandango en Xalapa, Suena y se baila la Bamba | https://commons.wikimedia.org/wiki/File:Fandango_en_Xalapa,_Suena_y_se_baila_la_Bamba.webm | Koffermejia | CC0, https://creativecommons.org/publicdomain/zero/1.0/ | 2160x3840 |
| 6 | maracatu-pirenopolis | Ipade Maracatu de no coreto de Pirenópolis carnaval 2026 | https://commons.wikimedia.org/wiki/File:Ipade_Maracatu_de_no_coreto_de_Piren%C3%B3polis_carnaval_2026.webm | Gabriel Rovo Dias | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 7 | myrtle-falls | 2024-10-12, Myrtle Falls (Mount Rainier National Park), IMG6620 | https://commons.wikimedia.org/wiki/File:2024-10-12,_Myrtle_Falls_(Mount_Rainier_National_Park),_IMG6620.webm | Steven Pavlov | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 8 | austria-waterfall | Wasserfall in Österreich 20170801 | https://commons.wikimedia.org/wiki/File:Wasserfall_in_%C3%96sterreich_20170801.webm | PantheraLeo1359531 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 9 | trio-huastecos | Trio huastecos versos | https://commons.wikimedia.org/wiki/File:Trio_huastecos_versos.webm | Koffermejia | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 10 | obi-ine-aho | The Obi being held back from charging at people at the Ine Aho festival | https://commons.wikimedia.org/wiki/File:The_Obi_being_held_back_from_charging_at_people_at_the_Ine_Aho_festival.webm | King Waltz | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |

## Homepage rotation: 10 high-resolution portrait videos added 2026-12-28 (fifth batch, repo-internal)

All ten are native vertical 4K portrait sources (2160x3840) from Wikimedia Commons, checked for letterbox, pillarbox and landscape sections, and carry an audible audio track. Each was scaled down to 1080x1920 H.264 with AAC audio; none was upscaled, and the delivered files are not 4K playback. No badge or credit is burned in. Brands named in the rotation entries are demo placements and are not affiliated with Billboard Slots or with the video authors. They are placed at the front of `videoRotation` and marked `newestSet: true`; the flag was removed from the previous newest set. The earlier 48 rotation videos stay in place after them, for 58 in total.

Viral ranking was not verified. None of these files is used on other Wikimedia projects (global usage count 0). They were chosen because the subjects are lively and, for the World Cup celebration, the fire Theyyam and the Yellowstone geyser, widely known.

| # | Rotation id | Video | Source | Author | Licence | Source resolution |
|---|-------------|-------|--------|--------|---------|-------------------|
| 1 | lion-parade | Parade des lions - Faux lions simb | https://commons.wikimedia.org/wiki/File:Parade_des_lions_-_Faux_lions_simb.webm | Issiaga0 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 2 | fire-theyyam | FIRE THEYYAM (Kandanar Kelan Theyyam) | https://commons.wikimedia.org/wiki/File:FIRE_THEYYAM.webm | Vivu92609 | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 3 | cdmx-worldcup-fans | Celebración en el Ángel CDMX por victoria de México ante Sudáfrica en el Mundial 2026 06 | https://commons.wikimedia.org/wiki/File:Celebraci%C3%B3n_en_el_%C3%81ngel_CDMX_por_victoria_de_M%C3%A9xico_ante_Sud%C3%A1frica_en_el_Mundial_2026_06.webm | Wotancito | CC BY 4.0, https://creativecommons.org/licenses/by/4.0 | 2160x3840 |
| 4 | raibeshe-dance | A video clip of Raibeshe an energetic folk martial dance at Poush utsav, Barisha club | https://commons.wikimedia.org/wiki/File:A_video_clip_of_Raibeshe_an_energetic_folk_martial_dance_at_Poush_utsav,_Barisha_club.webm | Sumita Roy Dutta | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 5 | fruit-carts | 男人和小孩搬运水果，其乐无穷。 | https://commons.wikimedia.org/wiki/File:%E7%94%B7%E4%BA%BA%E5%92%8C%E5%B0%8F%E5%AD%A9%E6%90%AC%E8%BF%90%E6%B0%B4%E6%9E%9C%EF%BC%8C%E5%85%B6%E4%B9%90%E6%97%A0%E7%A9%B7%E3%80%82.webm | Flypotato132 | CC BY 4.0, https://creativecommons.org/licenses/by/4.0 | 2160x3840 |
| 6 | assumption-dances | Assumption of Mary celebration with traditional dances | https://commons.wikimedia.org/wiki/File:Assumption_of_Mary_celebration_with_traditional_dances.webm | Avetisyan Ani | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 7 | iyase-arrival | Arrival of the Iyase of Issele Uku to pay homage to the Obi | https://commons.wikimedia.org/wiki/File:Arrival_of_the_Iyase_of_Issele_Uku_to_pay_homage_to_the_Obi.webm | King Waltz | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 8 | king-returns | The King returns joyfully after completing his ritual at the market square | https://commons.wikimedia.org/wiki/File:The_King_returns_joyfully_after_completing_his_ritual_at_the_market_square.webm | King Waltz | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 9 | palace-drummers | Traditional palace drummers performing for the Queen mother of Issele Uku | https://commons.wikimedia.org/wiki/File:Traditional_palace_drummers_performing_for_the_Queen_mother_of_Issele_Uku.webm | King Waltz | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 10 | ledge-geyser | Ledge Geyser (Norris Geyser Basin, Yellowstone National Park) 2021-08-09, video3 | https://commons.wikimedia.org/wiki/File:Ledge_Geyser_(Norris_Geyser_Basin,_Yellowstone_National_Park)_2021-08-09,_video3.webm | Steven Pavlov | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |

## Homepage rotation: 10 portrait videos on humanoids, autonomous vehicles and AI added 2026-12-28 (sixth batch, repo-internal)

Ten native vertical portrait sources, checked for letterbox, pillarbox and landscape footage, each with an audible audio track. Landscape autonomous-vehicle sources (Avride, Ashdod, Hof shuttle, Ruqi robotaxi) were not used. Each file was encoded to 1080x1920 H.264 with AAC audio. Sources that were already 1080x1920 were not upscaled; 2160x3840 sources were scaled down. Delivered playback is 1080x1920, not 4K. bolivia-terminator had a quiet source track (peak about -19.5 dB) and was loudness-normalised so the audio is clearly audible. chatgpt-deepseek had non-square source pixels and was encoded with square pixels at 1080x1920. No badge or credit is burned in. Brands named in the rotation entries are demo placements and are not affiliated with Billboard Slots or with the video authors. They are placed at the front of `videoRotation` and marked `newestSet: true`; the flag was removed from the previous newest set. The earlier 58 rotation videos stay in place after them, for 68 in total.

Viral ranking was not verified.

Topic split: humanoids 2 (bolivia-humanoid, bolivia-terminator); autonomous or unmanned vehicles 4 (ipex-line, smet, usv-philippines, new-tech-10mtn); AI 4 (hannah-fry-ai, chatgpt-deepseek, wiki-ai, ai-pintar). None of the AI clips is a dedicated superintelligence documentary; they cover AI capability, AI models and AI's effect on people.

| # | Rotation id | Video | Source | Author | Licence | Source resolution |
|---|-------------|-------|--------|--------|---------|-------------------|
| 1 | bolivia-humanoid | Robot Humanoide, Robotics Creators Bolivia | https://commons.wikimedia.org/wiki/File:Robot_Humanoide,_Robotics_Creators_Bolivia.webm | SilvEsth | CC0, https://creativecommons.org/publicdomain/zero/1.0/ | 1080x1920 |
| 2 | ipex-line | Ipex-line-drive | https://commons.wikimedia.org/wiki/File:Ipex-line-drive.webm | NASA | Public domain (NASA) | 1080x1920 |
| 3 | hannah-fry-ai | Is AI better at maths than people? - Hannah Fry | https://commons.wikimedia.org/wiki/File:Is_AI_better_at_maths_than_people%3F_-_Hannah_Fry_-science_-ai_-maths.webm | The Royal Society | CC BY 4.0, https://creativecommons.org/licenses/by/4.0 | 2160x3840 |
| 4 | bolivia-terminator | Terminator T-800 y la colección de dinosaurios animatronicos, Robotics Creators Bolivia | https://commons.wikimedia.org/wiki/File:Terminator_T-800_y_la_colecci%C3%B3n_de_dinosaurios_animatronicos,_Robotics_Creators_Bolivia.webm | SilvEsth | CC0, https://creativecommons.org/publicdomain/zero/1.0/ | 2160x3840 |
| 5 | smet | 10th Mountain Division Soldiers utilize the Small Multipurpose Equipment Transport during Combined Resolve 25-1 | https://commons.wikimedia.org/wiki/File:10th_Mountain_Division_Soldiers_utilize_the_Small_Multipurpose_Equipment_Transport_during_Combined_Resolve_25-1_(949710).webm | U.S. Army video by Pfc. Jolene Cintron | Public domain (US Army) | 1080x1920 |
| 6 | chatgpt-deepseek | Perbandingan ChatGPT dan DeepSeek | https://commons.wikimedia.org/wiki/File:Perbandingan_ChatGPT_dan_DeepSeek.webm | Fikroza Syahron | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 1088x1920 |
| 7 | usv-philippines | Salaknib 2026: U.S. Soldiers Launch Unmanned Surface Vessels in the Philippines | https://commons.wikimedia.org/wiki/File:Salaknib_2026-_U_S_Soldiers_Launch_Unmanned_Surface_Vessels_in_the_Philippines_(1010844).webm | U.S. Army 28PAD by Spc. Justin Hicks | Public domain (US Army) | 1080x1920 |
| 8 | wiki-ai | What is the role of Wikipedia in the age of AI – A WIKI MINUTE 9-16 | https://commons.wikimedia.org/wiki/File:What_is_the_role_of_Wikipedia_in_the_age_of_AI_%E2%80%93_A_WIKI_MINUTE_9-16.webm | Wikimedia Foundation | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 2160x3840 |
| 9 | new-tech-10mtn | 10th Mountain Division employs new technology during Combined Resolve 25-1 (Ghost X drone) | https://commons.wikimedia.org/wiki/File:10th_Mountain_Division_employs_new_technology_during_Combined_Resolve_25-1_(950098).webm | U.S. Army video by Spc. Jennifer Posy | Public domain (US Army) | 1080x1920 |
| 10 | ai-pintar | AI Bikin Manusia Makin Pintar atau Bodoh | https://commons.wikimedia.org/wiki/File:AI_Bikin_Manusia_Makin_Pintar_atau_Bodoh.webm | Hallodunia | CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0 | 1080x1920 |

## Homepage rotation: 7 humanoid robot videos added 2026-12-29 (seventh batch, repo-internal)

Landscape Wikimedia Commons sources cropped to a centred full-frame 9:16 and scaled to 1080x1920 H.264 with the original AAC audio (no added music). Each was checked for an audible track (mean volume between -15 and -22 dB) and checked frame by frame for robots in shot. A silent Bolivia museum clip and interview-heavy expo and Jinan clips were not used.

| # | Slug | Source | Author | Licence | Trim |
|---|------|--------|--------|---------|------|
| 1 | humanoid-engineai-dance | https://commons.wikimedia.org/wiki/File:2025-3-17_Engine_AI_plays_Axe_Gang_Dance.webm | Chine News Service | CC BY 4.0 | 8s to 48s |
| 2 | humanoid-t800-launch | https://commons.wikimedia.org/wiki/File:%E4%BC%97%E6%93%8ET800%E5%85%A8%E5%B0%BA%E5%AF%B8%E6%9E%81%E8%87%B4%E9%AB%98%E6%95%88%E8%83%BD%E9%80%9A%E7%94%A8%E4%BA%BA%E5%BD%A2%E6%9C%BA%E5%99%A8%E4%BA%BA%E6%AD%A3%E5%BC%8F%E5%8F%91%E5%B8%83.webm | 中国新闻社 | CC BY 3.0 | 14s to 44s |
| 3 | humanoid-robot-football | https://commons.wikimedia.org/wiki/File:%E7%9B%B4%E5%87%BB%E4%BA%BA%E5%BD%A2%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%B6%B3%E7%90%83%E8%B5%9B_%E4%B8%AD%E5%9B%BD%E6%88%98%E9%98%9F%E5%8D%B3%E5%B0%86%E5%BE%81%E6%88%98%E5%B7%B4%E8%A5%BFRoboCup.webm | 中国新闻社 | CC BY 3.0 | 145s to 164s |
| 4 | humanoid-robocup | https://commons.wikimedia.org/wiki/File:%E7%9B%B4%E5%87%BB%E4%BA%BA%E5%BD%A2%E6%9C%BA%E5%99%A8%E4%BA%BA%E8%B6%B3%E7%90%83%E8%B5%9B_%E4%B8%AD%E5%9B%BD%E6%88%98%E9%98%9F%E5%8D%B3%E5%B0%86%E5%BE%81%E6%88%98%E5%B7%B4%E8%A5%BFRoboCup.webm | 中国新闻社 | CC BY 3.0 | 110s to 138s |
| 5 | humanoid-7s-store | https://commons.wikimedia.org/wiki/File:%E7%A7%91%E5%B9%BB%E7%85%A7%E8%BF%9B%E7%8E%B0%E5%AE%9E%EF%BC%81%E4%B8%AD%E5%9B%BD%E9%A6%96%E5%AE%B6%E4%BA%BA%E5%BD%A2%E6%9C%BA%E5%99%A8%E4%BA%BA7S%E5%BA%97%E5%9C%A8%E6%AD%A6%E6%B1%89%E5%BC%80%E4%B8%9A.webm | 中国新闻社 | CC BY 3.0 | 100s to 130s |
| 6 | humanoid-4s-store | https://commons.wikimedia.org/wiki/File:%E6%8E%A2%E8%AE%BF%E5%85%A8%E7%90%83%E9%A6%96%E5%AE%B6%E5%85%B7%E8%BA%AB%E6%99%BA%E8%83%BD%E6%9C%BA%E5%99%A8%E4%BA%BA4S%E5%BA%97%E4%B8%8E%E4%B8%BB%E9%A2%98%E9%A4%90%E5%8E%85.webm | 中国新闻社 | CC BY 3.0 | 112s to 142s |
| 7 | humanoid-traffic-985 | https://commons.wikimedia.org/wiki/File:%E6%B5%99%E6%B1%9F%E6%9D%AD%E5%B7%9E%E2%80%9C985%E2%80%9D%E5%8F%B7AI%E4%BA%A4%E7%AE%A1%E6%9C%BA%E5%99%A8%E4%BA%BA%E4%B8%8A%E8%A1%97%E2%80%9C%E6%8A%A4%E8%80%83%E2%80%9D.webm | 中国新闻社 | CC BY 4.0 | 0s to 30s |
