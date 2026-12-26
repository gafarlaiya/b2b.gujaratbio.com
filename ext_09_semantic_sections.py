# Buyer-intent sections for three keyword pages (Dec 2026):
#   "best humic acid manufacturer in India"       -> /humic-acid-manufacturer-india
#   "organic fertilizers manufacturer India"       -> /organic-fertilizer-manufacturer-india
#   "agricultural biostimulant suppliers India"   -> /biostimulants-manufacturer-india
# SEM_SEC[path] is HTML for one extra <section>; SEM_FAQ[path] adds FAQs (and FAQ schema).
# Loaded from build.py before the pages are built. Only facts already stated on the site.

SEM_SEC = {}
SEM_FAQ = {}

# ---------------------------------------------------------------- humic
SEM_SEC["/humic-acid-manufacturer-india"] = (
 '<section class="section"><div class="wrap"><div class="sec-head"><h2>How to judge the best humic acid manufacturer in India</h2>'
 '<p>Lists of top humic acid companies rank by size or advertising, not by what is in the bag. Ask any manufacturer, us included, these five things.</p></div>'
 '<div class="prose">'
 '<h3>1. Do they make it, or trade it?</h3><p>Ask for the plant address and whether they extract the humic themselves. A trader cannot tell you how a batch was made.</p>'
 '<h3>2. Which alkali did they use?</h3><p>Potassium hydroxide gives potassium humate. Caustic soda gives sodium humate, which is cheaper to make and adds sodium to the soil. Ask for the potassium and sodium content on the certificate. See <a href="/resources/sodium-humate-fco-risk-for-biostimulant-brands">the sodium humate risk for brands</a>.</p>'
 '<h3>3. How was the percentage tested?</h3><p>Ask for humic and fulvic acid by weight on an ash-free basis, by ISO 19822:2018 or the 2014 AOAC method. Colour tests and some older methods read high. See <a href="/resources/98-percent-humic-acid-label-meaning">what a 98% humic claim can mean</a> and <a href="/resources/potassium-humate-specifications-and-tests">potassium humate specifications and tests</a>.</p>'
 '<h3>4. Is it a Schedule VI grade?</h3><p>A humic product sold in India must match a notified Schedule VI specification and the maker\'s authorisation. Ask for the NOC copy and the exact grade name.</p>'
 '<h3>5. Will they put it in writing?</h3><p>A specification sheet, a third-party test report for your batch, a free sample, and clear terms on minimum order and dispatch.</p>'
 '<h3>What to write into your purchase specification</h3></div>'
 + table(["Line", "What to ask for"], [
     ["Grade", "The exact Schedule VI grade name, for example potassium humate 49% powder"],
     ["Humic and fulvic acid", "Per cent by weight, ash-free, with the test method named"],
     ["Alkali", "Potassium, with the sodium content stated"],
     ["Solubility", "Per cent soluble in water, for liquid and drip use"],
     ["pH", "The range, for tank mixing"],
     ["Moisture", "The maximum per cent"],
     ["Pack and label", "Pack size, and your label or ours"],
     ["Documents", "Specification sheet, NOC copy, test report for each batch"]]) +
 '<div class="prose" style="margin-top:1rem"><h3>How we answer these five</h3>'
 '<p>We extract humic substances at our own plant in Shihor, Bhavnagar, with potassium, by a mild process without harsh chemicals, very high pH or heat. Our eight humic and fulvic grades are Schedule VI grades under our Gujarat NOC. Every quote comes with a specification sheet and NOC copy, and we send a third-party test report on request and a free sample. There is no minimum order, and dispatch takes about one week.</p></div>'
 '</div></section>')
SEM_FAQ["/humic-acid-manufacturer-india"] = [
 ("Which is the best humic acid manufacturer in India?", "There is no official ranking. The best supplier for you makes the product itself, uses potassium rather than sodium, names the test method behind its percentage, sells a Schedule VI grade and gives a test report for your batch. Ask every supplier the same questions and compare the answers."),
 ("Which humic acid is best, 98% or 12%?", "The number alone does not tell you. A 98% figure is often solubility, and a 12% liquid can carry more usable humic per rupee than a cheap flake. Compare humic content measured by the same method, and check the sodium."),
 ("Is sodium humate allowed under FCO?", "The Schedule VI humic specifications we have reviewed describe the ingredient as potassium humate from leonardite, and sodium humate is not a listed form in them. Check the latest gazette for your grade.")]

# ---------------------------------------------------------------- organic
SEM_SEC["/organic-fertilizer-manufacturer-india"] = (
 '<section class="section"><div class="wrap"><div class="sec-head"><h2>Types of organic fertilizer in India, and what each must meet</h2>'
 '<p>The Fertiliser Control Order sets a separate standard for each organic fertilizer, and biofertilisers and biostimulants have their own schedules. The category tells you which test report to ask for.</p></div>'
 + table(["Category", "What it is", "Main checks in the FCO standard"], [
     ["City compost", "Composted municipal organic waste", "Organic carbon, C:N ratio, moisture, heavy metals"],
     ["Vermicompost", "Organic matter digested by earthworms", "Organic carbon, NPK, C:N ratio, moisture"],
     ["Fermented organic manure (FOM) and liquid FOM", "Digestate from biogas plants", "Organic carbon, NPK, heavy metals"],
     ["Phosphate-rich organic manure (PROM)", "Organic matter composted with rock phosphate", "Total organic carbon at least 8%, total P<sub>2</sub>O<sub>5</sub> at least 8%, C:N below 20:1, pH 6.5 to 8.0, moisture up to 25%, heavy-metal limits"],
     ["Bio-enriched organic manure", "Organic manure carrying beneficial microbes", "Organic carbon, viable microbe count"],
     ['Biofertilisers (Schedule III)', 'Rhizobium, Azotobacter, Azospirillum, PSB, KMB, ZSB, mycorrhiza and consortia', 'Viable count, contamination, shelf life'],
     ['Biostimulants (Schedule VI)', 'Humic and fulvic acids, seaweed extracts, protein hydrolysates, amino acids, botanicals', 'The notified specification for each grade']]) +
 '<p class="mute" style="margin-top:.6rem">PROM figures: FCO specification as amended to December 2025. Full detail on each type: <a href="/resources/organic-fertilizer-types-under-fco">organic fertilizer types under FCO</a>.</p>'
 '<div class="prose"><p>We make <a href="/biofertilisers-manufacturer-india">11 biofertiliser types</a> and <a href="/biostimulants-manufacturer-india">36 biostimulant grades</a> under our Gujarat NOC, and organic and bio-enriched organic granules to your specification.</p>'
 '<h3>What to ask any organic fertilizer manufacturer</h3>'
 + ul(["Which FCO category and grade the product is, and whether it is on their authorisation",
       "Whether they make it at their own plant, or buy and repack it",
       "A test report against that category's standard, with heavy metals for compost-type products",
       "For biofertilisers, the viable count at dispatch and the shelf life",
       "Pack sizes, minimum order, dispatch time and who pays freight"]) +
 '</div></div></section>')
SEM_FAQ["/organic-fertilizer-manufacturer-india"] = [
 ("Who are the organic fertilizer manufacturers in India?", "Cooperatives and large fertiliser companies make city compost, FOM and PROM, and many smaller firms make vermicompost, biofertilisers and biostimulants. Gujarat Bio Organics makes biostimulants, biofertilisers and organic granules at its plant in Shihor, Bhavnagar, for bulk, private-label and export buyers."),
 ("What is PROM fertilizer?", "Phosphate-rich organic manure: organic matter composted with rock phosphate. The FCO standard asks for at least 8% total organic carbon and at least 8% total phosphate (P2O5), with a C:N ratio below 20:1."),
 ("Are biostimulants organic fertilizers?", "Not in law. In India, biostimulants are regulated under Schedule VI and biofertilisers under Schedule III. Many biostimulants come from natural sources such as seaweed and leonardite, and they are used in organic programmes.")]

# ---------------------------------------------------------------- biostimulant suppliers
SEM_SEC["/biostimulants-manufacturer-india"] = (
 '<section class="section"><div class="wrap"><div class="sec-head"><h2 id="suppliers">Agricultural biostimulant suppliers in India: manufacturer, trader or importer?</h2>'
 '<p>Three kinds of company sell biostimulants in India. All are called suppliers, but they can promise different things.</p></div>'
 + table(["Supplier type", "What they can tell you", "What to check"], [
     ["Manufacturer", "How each batch was made, from raw material to pack", "Plant address, NOC for the exact grades, batch test report"],
     ["Trader or repacker", "What the label says", "Who made it, and whether the maker's authorisation covers their pack"],
     ["Importer", "The foreign maker's documents", "Indian listing of the grade, import papers, local stock"]]) +
 '<p style="margin-top:1rem">Gujarat Bio Organics is a manufacturer: all 36 grades on this page are made and packed at our own plant in Shihor, Bhavnagar.</p>'
 '<h3>Ways we supply biostimulants</h3>'
 + table(["Supply model", "Who it suits", "What you get"], [
     ['<a href="/bulk-supply">Bulk</a>', "Brands, blenders, plantations", "Drums, 1000 L IBC, 25 kg bags, jumbo bags"],
     ['<a href="/private-label-oem">Private label / OEM</a>', "Brand owners", "Your label, our grade and packing, no minimum order"],
     ['<a href="/ready-to-pack-biostimulant-formulations">Ready-to-pack formulations</a>', "New brands", "Finished formulations ready to fill"],
     ['<a href="/granules-for-npk-blenders">Granules for blenders</a>', "NPK and fertiliser makers", "Humic, seaweed and protein granules"],
     ['<a href="/become-a-distributor">Distribution</a>', "Dealers and distributors", "Our Immunity brand, with territory terms"],
     ['<a href="/export">Export</a>', "Importers", "FOB or CIF from Indian ports"]]) +
 '<div class="prose" style="margin-top:1rem"><h3>Five checks before you choose a biostimulant supplier</h3>'
 + ul(["The grade name matches Schedule VI exactly, and the supplier's authorisation covers it",
       "A specification sheet and a third-party test report for the batch you will receive",
       "Batch-to-batch consistency: ask for reports from two or three past batches",
       "Clear terms: minimum order, lead time, sample policy and who pays freight",
       "A plant visit, or at least photos and video of the plant and lab"]) +
 '<p>The full list is in our <a href="/resources/choosing-a-biostimulant-manufacturer-checklist">checklist for choosing a biostimulant manufacturer</a>.</p></div>'
 '</div></section>')
SEM_FAQ["/biostimulants-manufacturer-india"] = [
 ("Who are the agricultural biostimulant suppliers in India?", "Manufacturers, traders and importers all supply biostimulants in India. Gujarat Bio Organics manufactures 36 Schedule VI biostimulant grades at its own plant in Bhavnagar, Gujarat, and supplies them in bulk, private label, ready-to-pack and export."),
 ("What is the minimum order for biostimulants?", "We have no minimum order. Trial quantities are quoted too, and dispatch is about one week from a confirmed order."),
 ("Can a supplier sell a biostimulant that is not in Schedule VI?", "No. Provisional registrations have stood invalid since 17 June 2025, so a biostimulant sold in India must match a notified Schedule VI specification.")]
