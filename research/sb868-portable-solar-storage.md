# SB 868: qualifying plug-in PV needs no utility approval; equipment evidence remains open

**Price supported storage before adding panels.** Compare each component's cost with its own additional saving. European equipment provides cost and design references for possible US systems. The comparison uses manufacturer prices checked October 24, 2026. It includes a future feed-in hub as an alternative to installed transfer equipment. Under the separate whole-meter schedule, the DPU-shaped two-battery case gives a stronger cost comparison than the higher-output Ultra X.

Exact system certification, accessible load, supported controls, and complete costs decide whether a modeled result applies. A grid-parallel purchase remains deferred while those inputs remain unresolved. SB 868 bars prior SDG&E approval for qualifying devices once its exemption takes effect on January 1, 2027. NEM/CEA compensation affects the economics; it is a separate question from statutory eligibility.

A selected-appliance pilot can answer useful questions with a borrowed or returnable supported battery if the owner later chooses that pilot. The household owns no battery. Selected-load measurements can improve the desk evaluation without a battery purchase or field pilot. Conditional modeled price ceilings do not establish a purchase budget.

This study separates electricity savings from backup. It does not authorize purchases, utility applications, or electrical work. A product-specific purchase recommendation remains deferred. The report publishes conditional model results. The existing report and glossary include the supported tariff qualifications. Issue #304 remains incomplete where the acceptance map names missing evidence.

## 1. The household already has solar and owns no battery

The owner confirmed **no installed battery** on 2026-10-22. Every battery here is prospective. The Powerwall is a hypothetical benchmark.

| Existing equipment or service | Evidence used |
|---|---|
| Rooftop PV | 30 Panasonic 335 W modules; 10.05 kW DC |
| Rooftop inverters | 30 Enphase IQ7X-96-2-US; 9.45 kW continuous AC |
| Electricity service | NEM 2.0; CEA Clean Impact Plus; EV-TOU-5 |
| EV charging | Two EVs; documented 11.5 kW charger; one documented 60 A charger circuit |
| Service constraints | 175 A main; 200 A bus; 50 A PV breaker; constrained circuit space |

Source: the documented project inventory, with public equipment values also recorded in [`installed_baseline` and `provenance`](../data/portable_solar_storage.json). Circuit labels have partial confidence. Equipment ratings do not establish spare service capacity or a permitted connection.

The inventory records a December 2019 permission-to-operate date. The original approval's capacity field and interconnection agreement are absent. Current panel DC capacity, inverter AC capacity, and utility-approved capacity are different quantities. Original capacity helps determine conventional expansion headroom under §4. It is not an SB 868 eligibility condition.

## 2. Five approaches answer different questions

| Approach | Useful comparison | Decision now |
|---|---|---|
| A. Plug-in PV without storage | Daytime import offsets versus the value of incremental exports | WAIT for exact certification, supported code-compliant connection, site yield, and costs; compare settlement scenarios separately |
| B. Plug-in PV with modular storage | Later import offsets versus the same battery without new panels | WAIT for exact combination certification, connection, controls, and costs; shared PV-plus-discharge cap applies to the modeled system |
| C. Storage using existing solar or cheap grid hours | Avoid new-panel cost; price charging and forgone existing export credit | Study a lawful storage connection independently; no blanket SB 868 battery exemption |
| D. Portable battery with directly connected appliances | Only measured selected-appliance energy and backup needs | Conditional measurement pilot; no household receptacle backfeed |
| E. Professionally connected home battery | Larger supported loads and transfer/backup capability versus a hypothetical Powerwall | WAIT for a design, exact controls, quote, and NEM treatment |

The model prices hardware **after the free EV schedule change**. That free change saves a modeled **$813.01/year**. The model shifts all eligible charging. It does not check trip deadlines or vehicle availability. Hardware never receives credit for that saving.

## 3. Law: qualifying devices need no prior utility approval from January 1, 2027

SB 868 is Chapter 985, signed/filed September 30, 2026. The Governor lists the signature. The official text endpoint returned HTTP 403; the chaptered text came from the disclosed [LegiScan mirror](https://legiscan.com/CA/text/SB868/2025). The ordinary **January 1, 2027** effective date follows from the [Secretary of State's rule](https://www.sos.ca.gov/administration/bill-chapters). The exemption is not effective on this study date. [Governor's signed-bill list](https://www.gov.ca.gov/2026/09/30/governor-newsom-issues-legislative-update-9-30-2026/)

Section 8530(c) defines qualifying photovoltaic equipment or combinations through six conditions. They cover receptacle connection, onsite-consumption intent, current electrical-code compliance, NRTL plug-in-PV-system certification, and certified outage isolation. The limit is **1,200 W aggregate AC per dwelling**, across qualifying devices. NRTL means nationally recognized testing laboratory. [Chaptered text, §8530(c)](https://legiscan.com/CA/text/SB868/2025)

Section 8531(a) exempts qualifying devices from all interconnection requirements imposed by state law, the CPUC, and utility rules, including interconnection agreements. Section 8531(b) bars prior utility approval, device-related fees, and extra utility-required controls or equipment. Utilities may require simple online notification of address, make, model, and size. **Notification cannot require approval.** [Chaptered text, §8531(a)–(d)](https://legiscan.com/CA/text/SB868/2025)

Existing rooftop PV does not disqualify a household under these conditions. The hardwired rooftop array is distinct from the receptacle-connected devices that the definition covers. Original rooftop capacity and an individualized utility letter are not additional statutory eligibility conditions. Exact export compensation and battery-only qualification remain **not determined**. These questions do not remove the approval exemption. [Chaptered text, §§8530–8531](https://legiscan.com/CA/text/SB868/2025)

Section 8531 repeals January 1, 2030. Section 8532 then restricts sales of receptacle-connected PV devices that fail its specified code, certification, and isolation conditions. Neither automatic shutdown nor permanent exemption follows. Applicable future equipment and account treatment, and any compliance cost, remain unknown. Local code, fire, siting, mounting, and circuit checks remain separate. Recheck the [official chapter](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB868) before deployment.

No SB 868 notification form or implementation notice appeared in the checked SDG&E pages and official-domain research. That limited search does not prove absence or add an approval requirement. A vendor article is not authority for broader permit relief.

## 4. NEM protection needs the exact use and connection

The current compiled [NEM-ST tariff](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=871&utilId=SDGE) was retrieved on 2026-10-22. Sheet dates vary. SC 9(b), sheet 27, effective February 14, 2024, governs conventional expansion. Its limit is the greater of **10% of original interconnected nameplate capacity or 1 kW**, subject to onsite-load limits. Larger additions have separate-tariff or other authorized pathways.

The 1 kW floor allows a small-addition screen without the original capacity figure. Prior expansion can consume that allowance, so 1 kW of remaining headroom is not established. Original capacity, the applicable capacity method, expansion history, and onsite load determine the exact remaining allowance. This conventional rule is separate from SB 868's 1,200 W portable-device limit and approval exemption. [NEM-ST, SC 9(b)](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=871&utilId=SDGE)

SC 9(d), sheet 28, effective September 3, 2024, preserves the remaining legacy period for storage-only additions. Its **SGIP exception matters**. SGIP means Self-Generation Incentive Program. Under this exception, specified reservations accepted on/after June 4, 2024 require NBT transition, except the stated equity categories. An incentive cannot enter the purchase case without its tariff consequences. [NEM-ST, SC 9](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=871&utilId=SDGE)

SC 10 measures separate-inverter storage by AC nameplate power. Solar-paired storage at 10 kW or less uses small-storage rules, including an optional monthly export-credit cap. Larger storage needs the applicable metering/control route. Grid-charged exports do not receive unrestricted NEM credit by assumption. The printed 150%-of-PV limit suspension ends August 16, 2025; a later extension was not established. [NEM-ST, SC 10](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=871&utilId=SDGE)

[Rule 21](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=96&utilId=SDGE) covers NEM and non-export facilities. Parallel operation exceeds 60 cycles/one second. Storage charging remains subject to load rules. **Non-export alone does not remove interconnection requirements.** Transfer-isolated wiring needs its own topology check. Use the [SDG&E installation process](https://www.sdge.com/solar/solar-and-battery-installation-center) outside an established exemption.

[CEA Personal Impact](https://thecleanenergyalliance.org/personal-impact/) accumulates generation charges and credits through the annual relevant period. Its published net-surplus rate is $0.06/kWh; direct payment starts at $100. Those terms do not establish SB 868 compensation. This study keeps avoided CEA imports, forgone existing-PV credit, and hypothetical new-export credit separate. San Diego Community Power programs do not establish this CEA household's eligibility.

The tariff prices NBC from consumption net of exports within each metered interval, without cross-interval credit offsets. The canonical model uses [`rates.nbc_kwh`](../analysis/rates.py) to sum `max(physical imports − physical exports, 0)` within each fifteen-minute interval. The [NBC reconciliation](../data/nbc_bill_reconciliation.json) supports this numerical basis across 15 covered bill periods. Exact utility interval mapping, source precision, grouped rounding, historical rate segments, and midnight cutoffs remain unresolved. Uncredited physical exports still enter modeled NBC netting; their compensation and interconnection eligibility remain separate questions. [NEM-ST, SC 1(f) and 3(d)](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=871&utilId=SDGE)

## 5. Exact system certification remains unproved

UL's January 8, 2026 [plug-in solar framework](https://www.ul.com/news/ul-solutions-debuts-testing-and-certification-framework-safer-plug-solar-across-united-states) uses UL 3700. An inverter's UL 1741 claim, battery's UL 1973 claim, or storage claim under UL 9540 does not establish plug-in-PV-system certification.

The [UL Product iQ search](https://productiq.ulprospector.com/en/search?term=EcoFlow) was inaccessible. The [CSA directory](https://www.csagroup.org/testing-certification/product-listing/) yielded no established exact-model result. The [Intertek directory](https://ramuk.intertekconnect.com/WebClients/ITS/DLP/products.nsf/$$Search?OpenForm) search returned EcoFlow records, but no checked scope established these candidate systems under UL 3700. This is a limited search, not proof that no certificate exists. A [connector listing](https://ramuk.intertekconnect.com/WebClients/ITS/DLP/products.nsf/4c8700f3b75987a08525777700583333/f495aa2862b2cfdd86258a8600343a37?OpenDocument) cannot establish the complete system's scope.

The certificate needs the NRTL's identity, file number, current directory record, and exact U.S. models. Check the component combination, connections, output/isolation conditions, firmware, and multi-unit use against the certificate's scope and installation instructions. The statute permits UL or an equivalent NRTL; it does not name UL 3700 as the exclusive route. **No candidate receives an unconditional eligible label.**

### Prospective SB 868 classification for STREAM uses

These classifications concern use after the exemption's effective date. They do not authorize installation today.

| Exact use | Classification | Missing evidence or reason |
|---|---|---|
| STREAM Ultra EF-EA-HD-U2K-1K2U plus PV through the supported receptacle connection | **Not determined** | Exact system certificate and circuit/code check; billing treatment belongs in the separate economic assessment |
| Same STREAM, battery-only, charged from existing rooftop/grid AC, with receptacle feed-in | **Not determined** | Photovoltaic statutory scope and independent storage/interconnection treatment |
| STREAM Ultra plus Microinverter, or multiple Ultra units within the dwelling cap | **Not determined** | Combination certificate and aggregate control; no separate allowance per unit |
| U.S. STREAM Microinverter plus panels, without storage | **Not determined** | Exact model/certificate and installation scope; the bundle store SKU is not a certificate |
| STREAM hardwired, or above the aggregate statutory cap | **Ineligible for this exemption** | Receptacle/output condition fails; ordinary connection pathway needs a design |

### DELTA uses need the appropriate appliance or transfer pathway

| Exact use | SB 868 classification | Connection assessment |
|---|---|---|
| DELTA Pro 3 EFD521 U.S.; supported appliance outputs | **Ineligible/outside scope** | Direct-appliance operation; only connected loads count |
| DELTA Pro Ultra EFYJ751-PCS-US + EFYJ751-BP; supported appliance outputs | **Ineligible/outside scope** | Direct-appliance operation; only connected loads count |
| DELTA Pro Ultra X EF-DU-001 + EFYJ751-BP; supported appliance outputs | **Ineligible/outside scope** | Direct-appliance operation; only connected loads count |
| Any DELTA output connected to an ordinary household receptacle for backfeed | **Ineligible as evaluated** | No supported feed-in connection or qualifying system certificate established; do not use |
| These DELTA models with supported inlet/transfer equipment or smart panel | **Ineligible for the receptacle-PV exemption** | Check the actual topology for electrical, permit, and isolation conditions; utility interconnection rules depend on whether the system operates in parallel |

“Ineligible/outside scope” does not mean ordinary supported appliance use is illegal. Transfer equipment does not become exempt plug-in PV merely because it uses a cord.

A future US feed-in hub is a separate assumed connection in the [European equipment comparison](#european-equipment-as-a-proxy-for-future-us-designs). The checked DELTA configurations above do not include that hub. The proxy establishes neither present US compatibility nor a qualifying complete-system certificate.

## 6. U.S. equipment evidence: ratings are not measured usable energy

Product observations below date to **2026-10-22**. STREAM, DP3, and DPU price/stock variants were rechecked on **2026-10-23**, with unchanged observations. Manual dates identify the checked document, not current firmware. Regional availability and accessories need separate checks.

| Candidate | Exact U.S. identity and checked manufacturer manual | Nominal capacity; continuous output |
|---|---|---|
| STREAM Ultra | EF-EA-HD-U2K-1K2U; store EFSTREAMULTRA800W-US; [36-page manual, 2025 copyright](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1753783795065/EcoFlow%20STREAM%20Ultra_User%20Manual.pdf); [NA safety V1.0](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/upload/1747017077422/Online-EcoFlow%20STREAM%20Ultra_Safety%20Instructions_en%2Bes_V1.0_NA.pdf) | 1.92 kWh; 120 V/60 Hz; 360 W default feed-in, conditional 800 W single-unit |
| DELTA Pro 3 | EFD521 U.S. entries; store EFDELTAPRO3-US; [45-page manual, export 2025-09-25](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1758794589811/EcoFlow%20DELTA%20Pro%203%20Portable%20Power%20Station_User%20Manual.pdf) | 4.096 kWh; 4 kW; 120/240 V |
| DELTA Pro Ultra | EFYJ751-PCS-US inverter + EFYJ751-BP battery; store DPU-US; [51-page manual, metadata 2025-07-25](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1753439627172/EcoFlow%20DELTA%20Pro%20Ultra%20User%20Manual.pdf) | 6.144 kWh per battery; 7.2 kW; 120/240 V |
| DELTA Pro Ultra X | EF-DU-001 inverter + EFYJ751-BP batteries; store DPUX-US; [34-page manual, export 2025-10-15](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1760495654551/EcoFlow%20DELTA%20Pro%20Ultra%20X_User%20Manual.pdf) | Two-battery bundle 12.288 kWh; 12 kW; 120/240 V |

The STREAM manual explicitly sets **360 W default feed-in**. Higher feed-in needs the documented dedicated-circuit or breaker/wire conditions plus app configuration. It describes **800 W single-unit** and **1,200 W combined** limits. These are distinct from battery capacity. STREAM battery charge is 1,050 W; grid AC input is 1,200 W; PV input is 2,000 W. Its U.S. voltage/model evidence does not establish a qualifying certificate. The NA safety instructions exclude connection to a load center with multiwire branch circuits. [NA Safety V1.0, page 1, instruction 7](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/upload/1747017077422/Online-EcoFlow%20STREAM%20Ultra_Safety%20Instructions_en%2Bes_V1.0_NA.pdf#page=1) Whether this household meets that condition remains unknown. [STREAM manual, grid connection and technical specifications](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1753783795065/EcoFlow%20STREAM%20Ultra_User%20Manual.pdf)

### Controls that can change savings or backup

| Equipment | Supported evidence | Still not determined |
|---|---|---|
| STREAM | Scheduled/fixed output; sensor-based control; local Bluetooth has restrictions; full system control needs internet | Offline schedule persistence, phase/CT coverage, exact output conditions, usable AC capacity, measured losses/standby |
| DELTA Pro 3 | Reserve/timers/output memory; local Bluetooth; supported transfer/inlet or SHP2 path | Exact schedule persistence; supported circuit coverage; U.S. high/low-voltage outputs cannot operate simultaneously |
| DELTA Pro Ultra | TOU; charge ceiling 50–100%; discharge floor 0–30%; reserve and Storm Guard can override schedules | Offline TOU persistence and interaction with the selected backup mode |
| Ultra X / SHP3 / Gateway | Operating modes and scheduled tasks; compatible inlet/cables needed; forecast feature uses Energy Master | Subscription price, offline behavior, exact installation controls |
| All candidates | Manufacturer nominal ratings and cycle claims | Load-dependent AC efficiency, usable AC kWh, minimum useful load, measured standby, firmware response, warranted throughput allowance |

Control sources are the linked manuals and [Gateway FAQ](https://us.ecoflow.com/products/smart-gateway). SHP3/Gateway supports DPU/Ultra X with specified hardware; **it does not support DP3**. DP3's supported home path includes SHP2 or an appropriate inlet/transfer arrangement. DPU supports the documented 30 A transfer and 50 A Hub arrangements. These options need a complete connection design.

A whole-meter model does not prove both split-phase legs are accessible. The STREAM [U.S. page](https://us.ecoflow.com/products/stream-ultra) places its stated Shelly arrangement on the monitored phase. The model does not resolve CT feedback, phase imbalance, surges, or competing control transients. STREAM premium AI features also need an app subscription; its price remains unknown.

### Advertised equipment prices and stock

The live manufacturer store JSON distinguishes available variants from hidden “Sold out” page images. An `available` flag does not promise delivery or California installation eligibility.

| Equipment/configuration | Advertised price | Store status on 2026-10-22; primary source |
|---|---:|---|
| STREAM Ultra; Ultra + Microinverter | $1,399; $1,599 | Unavailable; page states March 2027 restock. [Page](https://us.ecoflow.com/products/stream-ultra), [JSON](https://us.ecoflow.com/products/stream-ultra.js) |
| DP3 base; DP3 + extra battery | $2,799; $4,459 | Cited variants available. [Page](https://us.ecoflow.com/products/delta-pro-3-portable-power-station), [JSON](https://us.ecoflow.com/products/delta-pro-3-portable-power-station.js) |
| DPU base; DPU + SHP2 | $4,199; $5,499 | Cited variants available. [Page](https://us.ecoflow.com/products/delta-pro-ultra), [JSON](https://us.ecoflow.com/products/delta-pro-ultra.js) |
| Ultra X base; + Gateway; + SHP3 | $7,999; $9,899; $10,999 | Cited variants available. [Page](https://us.ecoflow.com/products/delta-pro-ultra-x), [JSON](https://us.ecoflow.com/products/delta-pro-ultra-x.js) |
| Gateway alone, store EFATS-US | $1,999 | Cited variant available. [Page](https://us.ecoflow.com/products/smart-gateway), [JSON](https://us.ecoflow.com/products/smart-gateway.js) |

These are equipment observations, not installed quotes. The STREAM page's regional notices do not establish California permission. No address-specific checkout or installer quote supports this table.

The [U.S. warranty policy](https://us.ecoflow.com/pages/warranty-policy), updated October 20, 2025, lists ten years for STREAM/Microinverter and SHP2/SHP3/Gateway. It lists five years for DP3 and DPU/Ultra X inverter/battery. Normal wear and removal/reinstallation/integration costs are excluded. Stated cycle life is not a separately established throughput/capacity-retention warranty. Service, shipping, and labor exposure still need a written quote.

The advertised $0 [Live Installation Support](https://us.ecoflow.com/pages/live-installation-terms-conditions) is remote video guidance. It excludes onsite work, tools/materials, and PV wiring guidance. It does not supply a local design, permit, or compliance approval.

## European equipment as a proxy for future US designs

The European references let the study compare possible US designs before an exact US product exists. Manufacturer specifications describe the European equipment. US voltage, listing scope, compatible meters, and supported circuit arrangements remain assumptions or unresolved inputs. These prices are planning references; they are not US launch prices or import offers.

The calculations live in [`data/portable_equipment.json`](../data/portable_equipment.json), generated by [`analysis/portable_equipment.py`](../analysis/portable_equipment.py). Its `cases` hold the modeled bills; `new_pv_marginals` holds the panels' own saving. The `costs` section links each priced configuration to its matching cases. [TECHNICAL.md §3.32a](../TECHNICAL.md#332a-analysisportable_equipmentpy-european-equipment-and-cost-proxies) states the method and reproduction commands. Manufacturer price observations date to October 24, 2026.

### A feed-in hub and a transfer panel serve different connections

BLUETTI's European Balco Transfer Hub accepts a compatible power station's AC output and feeds up to 800 W into the grid. A separate bypass connection charges the station. Its manual permits compatible third-party stations with at least 1,000 W AC output. Advanced battery-state and AI controls depend on the supported BLUETTI model. Exact DELTA Pro Ultra or Ultra X compatibility remains an assumption. [Hub manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/07/0d47167c-8622-49d0-b8fc-92ce47d61641.pdf), [European product](https://www.bluettipower.eu/products/balco-transfer-hub).

The checked hub operates at 230 V and is sold in the Netherlands, Germany, and France. The model assumes a future compatible US hub. It does not propose the European unit for US wiring. Smart Home Panel, Gateway, and BLUETTI AT1 arrangements remain separate transfer options. Their costs are not mandatory costs of the assumed feed-in route. Each route still needs its own supported connection and complete quote.

The exact US DELTA Pro Ultra X bundle contains an inverter and two batteries for $7,999. The regular DELTA Pro Ultra with two batteries costs $6,199. BLUETTI APEX 300 plus two B500K batteries, bought separately, costs $5,077. These are battery-equipment prices before a hub, meter, panels, or installation. [Ultra X variant](https://us.ecoflow.com/products/delta-pro-ultra-x?variant=54714781171785), [regular Ultra variant](https://us.ecoflow.com/products/delta-pro-ultra?variant=41748275626057), [APEX](https://www.bluettipower.com/products/apex-300-home-battery-backup?variant=47351562174683), [B500K](https://www.bluettipower.com/products/b500k-expansion-battery?variant=47893756903643).

APEX supplies about 1.92 kW per 120 V leg in split-phase operation. Its 3.84 kW total does not establish access to all modeled load. Its solar inputs accept 12 to 60 V; Ultra X accepts 80 to 500 V. A panel string designed for one cannot automatically move to the other. APEX is IP20 and needs a dry location. [APEX US manual](https://cdn.shopify.com/s/files/1/0550/5620/3836/files/Apex_300_User_Manual_US_EN.pdf?v=1753955913), [Ultra X US manual](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1760495654551/EcoFlow%20DELTA%20Pro%20Ultra%20X_User%20Manual.pdf).

### Integrated European storage provides another price reference

EcoFlow STREAM Ultra X is a different product from DELTA Pro Ultra X. Each STREAM Ultra X contains 3.84 kWh and accepts 2 kW through four solar inputs. Its documented mains feed is 800 W. Higher appliance-output figures do not establish higher ordinary-receptacle feed-in. The comparison prices two-unit and three-unit systems, with one aggregate controller as a model assumption. [German specifications and exact standalone variant](https://de.ecoflow.com/products/stream-ultra-x?variant=56505094373757).

Zendure SolarFlow 800 Pro 2 contains 1.92 kWh and accepts five additional 1.92 kWh AB2000L batteries, for 11.52 kWh total. Its documented grid output is 800 W. The 1,200 W case assumes a future US adaptation. [SolarFlow](https://www.zendure.de/products/zendure-solarflow-800-pro-2), [AB2000L variant](https://www.zendure.de/products/zendure-solarflow-batterie-ab2000s-ab1000s?variant=56930921218426).

BLUETTI Balco 260 contains 2.56 kWh and accepts five BC260 expansion batteries. Its European manual lists 800, 1,000, and 1,200 VA variants at 230 V. The comparison uses four expansions for 12.8 kWh. The model assumes the stated AC power; the European ratings do not establish a US launch or certification. [Balco manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/07/69ded012-5399-47f9-a465-7ec07d4f71e9.pdf), [Balco 260](https://www.bluettipower.eu/products/bluetti-balco-260), [BC260](https://www.bluettipower.eu/products/bluetti-bc-260).

### Cost assumptions and omitted costs

The conversion uses EUR 1 = USD 1.1193, the ECB reference for October 23, 2026. German EcoFlow and Zendure prices use advertised 0% VAT variants. The calculation removes 19% VAT from BLUETTI's European prices before conversion. US sales tax remains excluded. [ECB reference](https://www.ecb.europa.eu/stats/shared/pdf/eurofxref.pdf?b76aa72c1bf4af718c0ae9a47c6b4704=).

The common panel allowance is $1,593.99 for four 400 W Renogy panels and their published US freight charge. It gives each common comparison 1.6 kW DC. Panel electrical matching, mounts, wiring, meter installation, site work, and other needed parts remain outside the subtotal. The separate Balco manufacturer bundle includes 1.8 kW of panels at its European package price. Its panel capacity and price basis differ from the common allowance. [US panel and freight source](https://www.renogy.com/products/400w-n-type-bifacial-solar-panel).

The STREAM references include a meter and parallel-cable allowances. The Zendure reference includes its 3CT-S meter. The APEX and DELTA references add the European hub and meter prices as a future US cost assumption. These allowances do not establish the final wiring or accessory list. [Shelly meter](https://de.ecoflow.com/products/ecoflow-shelly-smart-meter), [parallel cable](https://de.ecoflow.com/products/stream-parallel-cable), [Zendure meter](https://www.zendure.de/products/zendure-smart-meter-3ct), [BLUETTI meter](https://www.bluettipower.eu/products/s-meter).

Price sensitivities increase only EU-derived hardware by 50% and 100%. Known US battery prices and the common US panel allowance stay fixed. The Balco manufacturer bundle follows the European price multiplier, including its bundled panels. These are assumed cost increases, not predicted regional premiums. Simple payback divides the component subtotal by its matching annual saving. It excludes degradation, maintenance, financing, replacement, and all unquoted costs.

| Configuration with 1.6 kW DC panels | Nominal storage | Component subtotal | Simple payback at 800 W | Simple payback at assumed 1,200 W |
| --- | ---: | ---: | ---: | ---: |
| STREAM Ultra X x2 | 7.68 kWh | $3,907 | 3.91 years | 3.34 years |
| STREAM Ultra X x3 | 11.52 kWh | $4,992 | 4.87 years | 3.48 years |
| SolarFlow 800 Pro 2 + five AB2000L | 11.52 kWh | $4,687 | 4.57 years | 3.26 years |
| APEX 300 + two B500K + future hub | 13.0048 kWh | $7,045 | 6.87 years | 4.83 years |
| DELTA Pro Ultra + two batteries + future hub | 12.288 kWh | $8,167 | 7.96 years | 5.62 years |
| DELTA Pro Ultra X + two batteries + future hub | 12.288 kWh | $9,967 | 9.72 years | 6.86 years |
| Balco 260 + four BC260 + meter | 12.8 kWh | $5,868 | 5.72 years | 4.02 years |

Source: `portable_equipment.json → costs.rows`, excluding `balco_260_bundle`; every row uses the common US panel allowance and its included meter. Paybacks use the unrounded component subtotal. These are equipment-subtotal paybacks under assumed US designs. The 1,200 W column does not assert that each checked European product supports that grid output.

The separate Balco 12.8 kWh/1.8 kW bundle has a $4,529 component subtotal after VAT removal and conversion. Its modeled saving is $1,031.78/year at 800 W or $1,466.95/year at assumed 1,200 W. Those savings give subtotal paybacks of 4.39 or 3.09 years. The European bundle price and different panel capacity prevent a direct price comparison with the common US panel allowance.

If EU-derived hardware costs 50% more, the two-STREAM subtotal becomes $5,064 and the Zendure subtotal becomes $6,233. At assumed 1,200 W, their subtotal paybacks become 4.34 and 4.34 years. The artifact retains the corresponding 100% increase cases and each output limit. Source: `costs.rows[stream_x2, solarflow].cases[].price_sensitivities`.

### The battery earns most of the modeled saving

Every equipment case starts after the free EV schedule change, with existing rooftop solar and no home battery. The model uses the measured study year and frozen June 2026 rates. It charges through new PV and the super-off-peak grid channel, with a common 1.2 kW charge limit. Discharge serves remaining imports from 4pm to midnight. The cases assume 20% reserve, 85% round-trip efficiency, and 10 W total standby.

PV and battery discharge share the stated 800 or 1,200 W AC cap. Existing rooftop exports retain their modeled credit but stay outside this controller's solar-charge allocation. This accounting choice does not prove physically separate energy sources behind one meter. Added exports receive no credit; the model does not enforce zero export. Grid charging can coincide with rooftop exports.

The panels' own return compares the same battery with and without new panels. The combined purchase's return includes the battery's grid-rate saving. These two returns answer different purchase questions. Neither includes free-behavior savings, backup value, or program revenue. The equipment results cannot be added to savings from a separate NEM home battery. The joint cases below calculate those interactions on their own basis.

| Nominal storage with 1.6 kW DC panels | Saving/year at 800 W | Saving/year at assumed 1,200 W | Panels' own saving/year at 800 W | Panels' own saving/year at assumed 1,200 W |
| --- | ---: | ---: | ---: | ---: |
| 7.68 kWh | $998.96 | $1,168.21 | $95.58 | $133.64 |
| 11.52 kWh | $1,025.77 | $1,435.76 | $86.57 | $125.11 |
| 12.288 kWh | $1,025.77 | $1,452.79 | $86.57 | $122.32 |
| 12.8 kWh | $1,025.77 | $1,458.08 | $86.57 | $121.73 |
| 13.0048 kWh | $1,025.77 | $1,459.02 | $86.57 | $121.73 |

Source: `cases[].summary.annual_savings_usd` and the matched `new_pv_marginals` in `portable_equipment.json`. The common $1,593.99 panel/freight allowance takes 11.9 to 18.4 years to recover through these panel-only savings. That excludes mounts, electrical work, tax, degradation, and ownership costs. The shorter combined-purchase ratios above include savings that the battery earns without new panels.

The separate Balco bundle gives a different panel-cost comparison. Its advertised configurations differ by $254.90 after VAT removal and conversion. The 1.8 kW panels add $92.58/year at 800 W or $130.60/year at assumed 1,200 W. Those increments give 2.75 or 1.95 years before omitted costs. The cost difference is between advertised configurations; it is not a standalone panel quote or a US price forecast. Source: `costs.rows[balco_260_bundle].cases`.

At 800 W, the capacity increase from 7.68 to 11.52 kWh adds $26.81/year with the same panels. At assumed 1,200 W, it adds $267.55/year. The output limit changes the value of extra storage. Source: `capacity_marginals`, matched 1.6 kW PV cases. Supported load access and controls decide whether either result applies.

Whole-meter load access remains assumed. Actual phase access, circuit access, and controller coordination need a supported design. Multiple STREAM units or a separate hub may exceed the common standby and loss assumptions. The PV profile follows the existing rooftop shape; it does not represent measured panel placement. The model clips AC production before storage and excludes direct-DC clipping recovery. Larger inverter ratings add no output beyond the modeled feed-in cap.

## 7. Model basis: comparable deltas, not actual annual bills

The generic and joint model results below come from [`data/portable_solar_storage.json`](../data/portable_solar_storage.json), generated by [`analysis/portable_solar_storage.py`](../analysis/portable_solar_storage.py). Scenario IDs select rows in `scenarios`; economics are each row's `economics`. The complete JSON holds every monthly bill, component, flow, and scenario. The [European equipment comparison](#european-equipment-as-a-proxy-for-future-us-designs) uses a separate artifact and evening schedule.

The comparison uses **2025-11-26 through 2026-11-25**, **35,040 meter intervals**, and frozen **June 2026 EV-TOU-5/CEA Clean Impact Plus rates**. It does not forecast 2027 prices. The modeled balance before settlement is $4,431.21 before the free change and $3,618.20 afterward. The shift uses 24.57 kWh of recorded exports. This assumes that charging and exports coincide within each 15-minute interval. Actual savings remain unknown.

Every bill and savings figure uses positive physical interval net for NBC, as §4 explains. Actual bills support that basis; they do not establish exact utility billing replication. These calculations remain conditional modeled estimates.

The [bill corpus boundary](../data/bill_corpus_boundary.json) covers service dates from 2024-05-25 through 2026-11-25, including all 365 study days. The separate NBC comparison covers 2025-09-26 through 2026-11-25. The NBC comparison spans 426 days. The model and bill audit cover the same study year without a gap. The model uses calendar months and fixed rates. Bills use statement periods and historical rates. The [reconciliation](../data/reprice_by_vintage.json) leaves $378.17 of the $467.08 model-to-bill difference unexplained. Hardware comparisons subtract complete modeled balances. They do not explain that residual. See [TECHNICAL.md, historical bill reconciliation](../TECHNICAL.md).

### Reproduction evidence

| Input/evidence | SHA256 recorded in `provenance` |
|---|---|
| Staged meter series | `b1f00428d11d4e146926da9baa0707aee6f0dd7e15e1b0e60dcc7ab9bc5ec5df` |
| SAM A | `2ede7205c826614129045bd859dc5744121be5f53322d800bb86894bd81faffd` |
| SAM B | `98dd23beb5f50f2996c1c5a01ff59243bf3a333fb748bad01031f19a0353b094` |
| Canonical rates | `8f33a5efd8df251e5006a6414fa5f8ce382b50e6634a45307cb219f11ff65b1c` |
| Public equipment parameters | `3a2965954f9127925edf79f7855b0e1342ad9d07fb8b25bceae80905779583b8` |

The JSON also hashes both production evidence artifacts and the canonical sizing reference. Raw meter/household records stay private.

The PV proxy follows existing rooftop production. It is not a measured portable south-facing system. A two-hour delay is a hypothetical west/delayed sensitivity, not an irradiance model. Shade and winter reductions are assumptions. Both DST transition dates have zero added PV; retained hourly production spreads across meter rows. Every meter row represents 0.25 elapsed hours. Site-specific orientation, mounting, shade, and DC-coupled clipping recovery remain unavailable.

The new base battery assumptions are **20% reserve, 85% round-trip efficiency, and 10 W continuous AC standby per modeled controller**. Those are assumptions, not product measurements. The simple schedule charges allowed surplus solar and super-off-peak grid energy; it discharges off/on-peak. It does not claim optimality or proven firmware support.

The physical model keeps imports, existing exports, added exports, direct PV use, charging sources, losses, curtailment, and SOC separate. SOC means stored DC energy. Each controller uses remaining load and solar. PV plus battery discharge shares the stated new-system AC ceiling. Batteries do not intentionally export. Annual SOC converges before billing; no initial energy subsidy enters savings.

### The preliminary optimistic screen answers a different question

The canonical price-aware screen assumes **90% efficiency, no reserve, no standby, full nominal capacity, and household load access**. Its 1.92 kWh/800 W case saves $518.03/year. A matching simple-schedule case saves $432.61/year before the new reserve/loss/standby assumptions. The STREAM-shaped revised 800 W case saves $292.27/year; the default 360 W case saves $253.63/year.

These results differ by control policy and assumptions. The canonical screen is not a product promise or a proven upper bound. The first preliminary capacity increment also changes power. The revised fixed-power capacity sweep below avoids that particular confounding change.

| Canonical optimistic capacity | Discharge / charge kW | Annual modeled saving |
|---|---|---|
| 1.92 kWh | 0.8 / 1.05 | $518.03 |
| 3.84 kWh | 1.2 / 1.2 | $949.84 |
| 5.76 kWh | 1.2 / 1.2 | $1,256.68 |
| 7.68 kWh | 1.2 / 1.2 | $1,458.48 |
| 11.52 kWh | 1.2 / 1.2 | $1,559.92 |
| 4.096 kWh | 4 / 1.8 | $1,046.37 |
| 6.144 kWh | 7.2 / 1.8 | $1,427.47 |
| 12.288 kWh | 7.2 / 1.8 | $2,249.23 |
| 13.5 kWh | 11.5 / 5 | $2,338.39 |

The 13.5 kWh canonical row reproduces the committed benchmark within $0.002. It remains hypothetical ownership. Hardware standalone payback cannot include the free fix.

## 8. Revised storage results: a conditional ceiling for each configuration

Every result below assumes access to the modeled household load. A directly connected refrigerator or office cannot claim these savings. Output/charge ratings in this table describe model inputs, not approved product installations.

The annual savings and price ceilings use the positive physical interval-net NBC basis and retain the billing-replication limits stated in §§4 and 7.

Five- and ten-year columns are **discounted break-even installed-price ceilings before unknown ownership costs**. They use 5% real discount, 1% annual savings decline, and zero real tariff escalation. Installed price, installed-price NPV, and actual asset payback remain unknown.

| Scenario | Capacity; discharge/charge caps | Annual saving | 5-year ceiling | 10-year ceiling |
|---|---|---|---|---|
| STREAM-shaped default, `stream_single_default_360w` | 1.92 kWh; 0.36/1.05 kW | $253.63 | $1,077.41 | $1,880.22 |
| STREAM-shaped conditional, `stream_single_conditional_800w` | 1.92 kWh; 0.8/1.05 kW | $292.27 | $1,241.51 | $2,166.60 |

The conditional output change adds only **$38.63/year**, with ceilings of **$164.10 over five years** and **$286.38 over ten years**. Those ceilings apply to the extra circuit/control cost, subject to all eligibility gates.

### Capacity at fixed generic 1.2 kW discharge/charge power

| Scenario | Capacity; discharge/charge caps | Annual saving | 5-year ceiling | 10-year ceiling |
|---|---|---|---|---|
| `battery_1.92kwh` | 1.92 kWh; 1.2/1.2 kW | $284.94 | $1,210.38 | $2,112.26 |
| `battery_3.84kwh` | 3.84 kWh; 1.2/1.2 kW | $659.41 | $2,801.12 | $4,888.31 |
| `battery_5.76kwh` | 5.76 kWh; 1.2/1.2 kW | $930.36 | $3,952.08 | $6,896.87 |
| `battery_7.68kwh` | 7.68 kWh; 1.2/1.2 kW | $1,137.55 | $4,832.19 | $8,432.78 |
| `battery_11.52kwh` | 11.52 kWh; 1.2/1.2 kW | $1,367.51 | $5,809.07 | $10,137.56 |

The 1.92 kWh/1.2 kW row is generic. It exceeds one STREAM Ultra's stated single-unit feed-in power. A single controller's 10 W standby across this capacity sweep does not prove actual multi-unit standby. Measure all units before product sizing.

### Larger, properly connected hypothetical storage

| Scenario | Capacity; discharge/charge caps | Annual saving | 5-year ceiling | 10-year ceiling |
|---|---|---|---|---|
| `large_4.096kwh_4kw` | 4.096 kWh; 4/1.8 kW | $700.20 | $2,974.41 | $5,190.71 |
| `large_6.144kwh_7.2kw` | 6.144 kWh; 7.2/1.8 kW | $1,054.78 | $4,480.61 | $7,819.22 |
| `large_12.288kwh_7.2kw` | 12.288 kWh; 7.2/1.8 kW | $1,840.90 | $7,819.96 | $13,646.81 |
| `large_12.288kwh_12kw` | 12.288 kWh; 12/1.8 kW | $1,841.01 | $7,820.46 | $13,647.68 |
| `large_13.5kwh_11.5kw` | 13.5 kWh; 11.5/5 kW | $1,929.66 | $8,197.03 | $14,304.85 |
| `large_27kwh_11.5kw` | 27 kWh; 11.5/8 kW | $2,438.23 | $10,357.40 | $18,074.96 |

The 4.096/6.144/12.288 kWh cases assume **1.8 kW charging**. This is not every connection's charging maximum. The 12.288 kWh/7.2 kW row is a DPU-shaped expansion comparison, not an Ultra X claim. The separate 12 kW row tests Ultra X-shaped output. The Powerwall-shaped 13.5 kWh case charges at 5 kW; the 27 kWh case assumes 8 kW charging.

### Extra batteries must earn their own cost

The following are integrated rebill differences, not sums of independent savings. Extra battery cost must fit its own ceiling.

| Increment | Extra annual saving | 5-year extra-cost ceiling | 10-year extra-cost ceiling |
|---|---|---|---|
| 1.92 → 3.84 kWh; fixed 1.2 kW | $374.48 | $1,590.74 | $2,776.04 |
| 3.84 → 5.76 kWh; fixed 1.2 kW | $270.95 | $1,150.95 | $2,008.56 |
| 5.76 → 7.68 kWh; fixed 1.2 kW | $207.19 | $880.12 | $1,535.91 |
| 7.68 → 11.52 kWh; fixed 1.2 kW | $229.97 | $976.88 | $1,704.77 |
| 6.144 → 12.288 kWh; fixed 7.2/1.8 kW | $786.12 | $3,339.35 | $5,827.59 |
| 13.5 → 27 kWh; charge power also rises 5 → 8 kW | $508.57 | $2,160.36 | $3,770.11 |

At the advertised $1,399 per unit, the last generic 3.84 kWh increment costs $2,798 in equipment alone. Its modeled equipment-only simple marginal payback is **12.17 years**. Tax, connection, subscriptions, and replacement can extend that period. It differs from the preliminary optimistic screen; neither is an installed quote.

### A small battery after a hypothetical home battery has lower value

| Controller priority | Total annual hardware saving | Small-system increment versus home battery | 5-year increment ceiling | 10-year increment ceiling |
|---|---|---|---|---|
| Home battery first | $2,159.78 | $230.12 | $977.52 | $1,705.89 |
| Small battery first | $2,206.98 | $277.32 | $1,178.02 | $2,055.79 |

These are alternative orders for one shared household. They are not additive. Sequential priority represents competition for energy/load, not proof that real CT controllers coordinate or remain stable. No home battery exists today, so this is not an installed-baseline purchase case.

## 9. New PV value depends strongly on incremental credit

The DC assumption is 1.25 times the AC cap. It is a scenario sizing choice. The AC-coupled proxy does not recover clipped DC energy directly into a battery.

“Credited” grants the existing NEM treatment to incremental meter exports as a hypothetical case. “Zero credit” removes credit from **all incremental meter exports**, including displaced rooftop exports. Baseline rooftop exports keep credit unless storage consumes them. This counterfactual allocation does not prove legal settlement or identify electrons.

“Zero export” curtails only new residual PV. It allows existing rooftop exports. It assumes perfect incremental control; it is not whole-site zero-export or proven product behavior. Zero-credit and zero-export happen to give equal bills in these cases, but physical exports and curtailment differ.

### Solar without storage

| AC cap / DC size | Credited annual saving | Zero-credit annual saving | Incremental zero-export annual saving |
|---|---|---|---|
| 0.4 kW / 0.5 kW | $237.72 | $58.49 | $58.49 |
| 0.8 kW / 1 kW | $474.46 | $107.35 | $107.35 |
| 1.2 kW / 1.5 kW | $710.92 | $151.09 | $151.09 |

Source IDs: `pv_{AC}kw_{treatment}`. The 0.8 kW AC/1 kW DC credited ceiling is **$2,015.45 over five years**, or **$3,517.21 over ten years**. Without incremental export credit, it falls to **$456.01** or **$795.80**. The same low ceilings apply to the perfect incremental-zero-export case. Preserving existing NEM matters more than assuming new exports receive its credits.

### Equal bills can hide different physical exports

For the 0.8 kW AC/1 kW DC solar-only case, the meter imports remain 22,771.94 kWh in each treatment. Credit and curtailment differ:

| Treatment | New PV AC delivered | New PV curtailed | Physical meter exports | Credited meter exports |
|---|---|---|---|---|
| `credited` | 1,642.70 kWh | 8.23 kWh | 11,329.58 kWh | 11,329.58 kWh |
| `zero_credit` | 1,642.70 kWh | 8.23 kWh | 11,329.58 kWh | 9,949.84 kWh |
| `zero_export` | 262.96 kWh | 1,387.97 kWh | 9,949.84 kWh | 9,949.84 kWh |

The credited and zero-credit cases deliver the same PV energy. Zero-export delivers less because it curtails the new surplus. Existing rooftop exports remain intact in this solar-only comparison.

### PV plus the same generic 3.84 kWh battery

The shared cap includes new PV and discharge together. The battery's individual discharge/charge settings remain 1.2 kW.

| Shared AC cap / DC size | Credited annual saving | Zero-credit annual saving | Incremental zero-export annual saving |
|---|---|---|---|
| 0.4 kW / 0.5 kW | $653.02 | $497.25 | $497.25 |
| 0.8 kW / 1 kW | $1,055.12 | $743.19 | $743.19 |
| 1.2 kW / 1.5 kW | $1,351.85 | $884.94 | $884.94 |

Source IDs: `combined_{AC}kw_{treatment}`. A larger cap changes both usable PV and discharge opportunities. Do not treat differences across these rows as panel-only value.

### Panel-only increments with a fixed 1.2 kW shared cap

These credited cases keep the same 3.84 kWh battery and output ceiling. They price new panels against storage using the existing array.

| Added panels | Extra annual saving | 5-year extra-cost ceiling | 10-year extra-cost ceiling |
|---|---|---|---|
| No new panels → 0.5 kW DC | $232.69 | $988.46 | $1,724.98 |
| 0.5 → 1 kW DC | $231.27 | $982.43 | $1,714.46 |
| 1 → 1.5 kW DC | $228.47 | $970.52 | $1,693.67 |

These panels require their own installed quotes and lawful export treatment. The JSON also reports PV-only increments under each export treatment. Direct daytime EV/appliance flexibility remains unavailable: vehicle presence and selected-load timing were not measured. Adoption after NEM ends remains unavailable; the present-2026 sensitivity below does not establish a future tariff or adoption value.

### Joint home-storage, balcony PV, and portable-storage comparison

The [balcony solar section](https://littledog-inds.github.io/SDGE-Analysis/#balcony-solar) shows these conditional model results. They do not establish a product-specific purchase recommendation. All cases retain the existing rooftop array and the post-free-EV-change baseline. No battery is installed.

Schema 3 contains 117 scenarios, 138 matched comparisons, and nine canonical references. The joint extension adds 42 scenarios: 12 home-plus-PV, 24 home-plus-PV-plus-portable, and six matched no-PV controls. Its 120 new marginal comparisons cover balcony after home, home after balcony, portable after home-plus-PV, and panels after matched home-plus-portable.

The primary case adds 1 kW DC PV behind a 0.8 kW shared AC cap and 3.84 kWh generic portable storage. The higher-cap sensitivity uses 1.5 kW DC and 1.2 kW shared AC. Each battery assumes 20% reserve, 85% round-trip efficiency, 10 W continuous AC standby, and whole-meter load access. Home storage has 13.5 or 27 kWh and retains its own discharge limit. The balcony cap covers added PV and portable discharge, including PV that charges the home battery. It does not cap home-battery discharge.

Generic home storage alone saves $1,929.66/year at 13.5 kWh or $2,438.23/year at 27 kWh. These schedule/reserve/loss assumptions differ from the canonical price-aware purchase model. Do not add the balcony increment below to either price-aware result. The steady-state sizing benchmark gives $2,338.39/year. The single-pass purchase model gives $2,339.30/year. The starting and ending charge assumptions account for the $0.91 difference. See [TECHNICAL.md §3.24](../TECHNICAL.md). The purchase model does not price a standing reserve.

Extra saving equals the home-storage-only bill minus the bill after the balcony system is added. Total saving equals the existing-rooftop, post-behavior bill with no added hardware minus the joint bill. Ranges cover home-first and portable-first controller priority. They are directional sensitivities, not uncertainty intervals or proof of real controller coordination.

| Home storage | Extra-export treatment | Balcony + portable extra saving/year | All added hardware total saving/year |
| --- | --- | --- | --- |
| None | Hypothetical credit | $1,055 | $1,055 |
| None | No extra credit | $743 | $743 |
| 13.5 kWh | Hypothetical credit | $616 to $688 | $2,545 to $2,618 |
| 13.5 kWh | No extra credit | $312 to $389 | $2,241 to $2,319 |
| 27 kWh | Hypothetical credit | $435 to $464 | $2,873 to $2,903 |
| 27 kWh | No extra credit | $129 to $165 | $2,567 to $2,603 |

Higher-cap sensitivity:

| Home storage | Extra-export treatment | Balcony + portable extra saving/year | All added hardware total saving/year |
| --- | --- | --- | --- |
| None | Hypothetical credit | $1,352 | $1,352 |
| None | No extra credit | $885 | $885 |
| 13.5 kWh | Hypothetical credit | $865 to $921 | $2,794 to $2,851 |
| 13.5 kWh | No extra credit | $393 to $467 | $2,322 to $2,397 |
| 27 kWh | Hypothetical credit | $649 to $686 | $3,087 to $3,124 |
| 27 kWh | No extra credit | $175 to $232 | $2,613 to $2,671 |

Source IDs: `combined_{cap}kw_{treatment}` without home storage; `home_{size}kwh_combined_{cap}kw_{treatment}_{order}` with it. Matched home baselines are `large_13.5kwh_11.5kw` and `large_27kwh_11.5kw`. Orders are `home_first` and `small_first`; treatments here are `credited` and `zero_credit`. New `zero_export` cases have equal bills to zero-credit cases while curtailment and physical exports differ.

#### Add panels and storage in either order

The first column below adds home storage after the balcony-plus-portable system. The second adds portable storage after home-plus-PV. The third adds panels after matched home-plus-portable. Every figure subtracts complete bills from the same behavior baseline and holds the retained hardware's parameters fixed. The corresponding `marginal_comparisons` entries state each before/after ID.

| Home storage | Shared AC cap | Extra-export treatment | Home after balcony + portable: extra/year | Portable after home + PV: extra/year | Panels after home + portable: extra/year |
| --- | --- | --- | --- | --- | --- |
| 13.5 kWh | 0.8 kW | Hypothetical credit | $1,490 to $1,563 | $176 to $248 | $423 to $426 |
| 13.5 kWh | 0.8 kW | No extra credit | $1,498 to $1,576 | $183 to $261 | $119 to $127 |
| 13.5 kWh | 1.2 kW | Hypothetical credit | $1,442 to $1,499 | $205 to $261 | $635 to $644 |
| 13.5 kWh | 1.2 kW | No extra credit | $1,438 to $1,512 | $214 to $288 | $163 to $190 |
| 27 kWh | 0.8 kW | Hypothetical credit | $1,818 to $1,847 | $14 to $44 | $404 to $405 |
| 27 kWh | 0.8 kW | No extra credit | $1,824 to $1,860 | $22 to $57 | $98 to $105 |
| 27 kWh | 1.2 kW | Hypothetical credit | $1,736 to $1,773 | $20 to $57 | $606 to $611 |
| 27 kWh | 1.2 kW | No extra credit | $1,728 to $1,786 | $28 to $86 | $131 to $157 |

The matched 0.8 kW no-PV controls use `home_{size}kwh_small_0.8kw_{order}`. The 27 kWh/1.2 kW controls use the same pattern. The 13.5 kWh/1.2 kW controls are `powerwall_then_small` and `small_then_powerwall`. Those controls keep the portable output limit equal to the combined case. Changing both the portable limit and the panels would not isolate panel value.

After larger home storage, the portable battery's own increment becomes small. Storage and PV use the same remaining load and energy; independent standalone savings cannot be added. The fixed-power capacity table in §8 also shows why each extra storage increment needs its own cost ceiling.

#### Joint incremental components

These are the primary system's incremental bill offsets after home storage, under home-first priority. Negative means added cost. Values use positive physical interval-net NBC and retain the billing-replication limits in §4. Display rounding can leave a cent difference between component cells and the total.

| Home storage | Extra-export treatment | Delivery | CEA generation | PCIA | NBC | Fixed daily charge | Total extra/year |
| --- | --- | --- | --- | --- | --- | --- | --- |
| None | Hypothetical credit | $547.60 | $479.65 | $20.56 | $7.31 | $0.00 | $1,055.12 |
| None | No extra credit | $390.92 | $349.41 | -$4.44 | $7.31 | $0.00 | $743.19 |
| 13.5 kWh | Hypothetical credit | $336.27 | $261.86 | $15.17 | $2.45 | $0.00 | $615.75 |
| 13.5 kWh | No extra credit | $182.45 | $133.41 | -$6.79 | $2.45 | $0.00 | $311.52 |
| 27 kWh | Hypothetical credit | $218.58 | $186.04 | $25.76 | $4.20 | $0.00 | $434.58 |
| 27 kWh | No extra credit | $64.24 | $56.64 | $3.79 | $4.20 | $0.00 | $128.86 |

The fixed daily electric charge remains unchanged. Gas remains unchanged and excluded from this electric model.

#### Complete incremental cost ceilings and assumed paybacks

`financial_sensitivities.incremental_complete_cost_sensitivities` contains 12 packages: PV-only and PV-plus-portable, no home/13.5 kWh/27 kWh home, and credited/zero-credit exports. Each row subtracts the matching home baseline and excludes home-battery cost. Combined home cases use home-first priority. Ceilings use 5% real discount, 1% annual savings decline, and zero real tariff escalation, before unknown ongoing ownership costs.

The four costs below are assumed complete incremental costs, not equipment advertisements or quotes. Long simple-payback ratios do not establish equipment life. Actual complete quotes, supported connections, equipment performance, and ownership costs remain unknown.

| Home; added system | Extra-export treatment | Five-year ceiling | Ten-year ceiling | $1,000 assumed: payback | $2,500 assumed: payback | $5,000 assumed: payback | $7,500 assumed: payback |
| --- | --- | --- | --- | --- | --- | --- | --- |
| None; PV only | Hypothetical credit | $2,015 | $3,517 | 2.1 yr | 5.3 yr | 10.5 yr | 15.8 yr |
| None; PV + portable | Hypothetical credit | $4,482 | $7,822 | 0.9 yr | 2.4 yr | 4.7 yr | 7.1 yr |
| None; PV only | No extra credit | $456 | $796 | 9.3 yr | 23.3 yr | 46.6 yr | 69.9 yr |
| None; PV + portable | No extra credit | $3,157 | $5,509 | 1.3 yr | 3.4 yr | 6.7 yr | 10.1 yr |
| 13.5 kWh; PV only | Hypothetical credit | $1,870 | $3,263 | 2.3 yr | 5.7 yr | 11.4 yr | 17.0 yr |
| 13.5 kWh; PV + portable | Hypothetical credit | $2,616 | $4,565 | 1.6 yr | 4.1 yr | 8.1 yr | 12.2 yr |
| 13.5 kWh; PV only | No extra credit | $546 | $953 | 7.8 yr | 19.4 yr | 38.9 yr | 58.3 yr |
| 13.5 kWh; PV + portable | No extra credit | $1,323 | $2,309 | 3.2 yr | 8.0 yr | 16.1 yr | 24.1 yr |
| 27 kWh; PV only | Hypothetical credit | $1,785 | $3,116 | 2.4 yr | 5.9 yr | 11.9 yr | 17.8 yr |
| 27 kWh; PV + portable | Hypothetical credit | $1,846 | $3,222 | 2.3 yr | 5.8 yr | 11.5 yr | 17.3 yr |
| 27 kWh; PV only | No extra credit | $456 | $796 | 9.3 yr | 23.3 yr | 46.6 yr | 69.9 yr |
| 27 kWh; PV + portable | No extra credit | $547 | $955 | 7.8 yr | 19.4 yr | 38.8 yr | 58.2 yr |

Each package also stores five- and ten-year NPV for every assumed cost. Its actual installed cost, actual simple payback, and actual-cost NPV remain null. Future subscription, maintenance, replacement, downtime, and compliance costs reduce the amount available for initial equipment and installation. Backup value and VPP revenue stay separate.

### Present-2026 NBT sensitivity: fixed flows, signed costs before settlement limits

**The three storage-only cases below have larger modeled hardware deltas under these NBT assumptions.** Credited added PV has a smaller delta. These are signed cost-ledger differences before settlement limits. They do not establish payable-bill savings or support a tariff-switch recommendation. The NEM tables and conditional price ceilings above retain their separate NEM basis.

The sensitivity uses the same 35,040 intervals from 2025-11-26 through 2026-11-25. It keeps physical imports, exports, charging sources, SOC, and controller order unchanged. It prices gross imports at frozen June 2026 EV-TOU-5/CEA rates, including gross-import NBC. NEM uses positive physical interval-net NBC instead. All credited exports receive the selected NBT prices, including exports from the existing rooftop array. This is a whole-account counterfactual; it establishes no SB 868 compensation rule.

The four cases combine `NBT00` and `NBT26` with two export-credit assumptions: delivery plus generation plus the CEA $0.01/kWh bonus, or delivery plus that bonus alone. Both vintages give equal results in the priced 2026 first year. Their equality says nothing about later years. The two credit assumptions reflect unresolved CEA generation-credit interpretation. Their extrema are not rigorous bounds on settlement savings.

SDG&E's methodology assigns generation export pricing to bundled customers. CEA states that Solar Impact uses the same SDG&E pricing plus its bonus. These statements leave the component interpretation unresolved. The sources were checked on 2026-10-23. [SDG&E export pricing](https://www.sdge.com/solar/solar-billing-plan/export-pricing), [CEA Solar Impact](https://thecleanenergyalliance.org/solar-impact/)

Each case stores `unchanged_behavior` and `post_free_fix` baselines. Each hardware row uses its own matched behavior baseline. The following rows all use `post_free_fix`, excluding free EV scheduling. The free EV change saves a modeled $832.37 under NBT with delivery, generation and bonus credits. With delivery and bonus alone, the modeled saving is $833.25. Under NEM, it is $813.01. These different pricing bases cannot be added together.

| Fixed physical scenario | NEM modeled annual saving | NBT delivery + generation + bonus annual signed delta | NBT delivery + bonus annual signed delta |
|---|---:|---:|---:|
| `stream_single_default_360w`; 1.92 kWh, 0.36/1.05 kW discharge/charge | $253.63 | $357.70 | $371.67 |
| `stream_single_conditional_800w`; 1.92 kWh, 0.8/1.05 kW | $292.27 | $430.53 | $451.30 |
| `battery_3.84kwh`; 3.84 kWh, 1.2/1.2 kW | $659.41 | $827.42 | $859.51 |
| `pv_0.8kw_credited`; 1 kW DC, 0.8 kW AC | $474.46 | $174.63 | $126.02 |
| `pv_0.8kw_zero_credit`; same PV | $107.35 | $109.35 | $109.35 |
| `combined_0.8kw_credited`; same PV plus 3.84 kWh storage | $1,055.12 | $913.24 | $889.48 |
| `combined_0.8kw_zero_credit`; same combined system | $743.19 | $858.68 | $874.97 |

Storage assumes 20% reserve, 85% round-trip efficiency, and 10 W continuous standby, with total-meter load access. The combined system shares a 0.8 kW cap across new PV and battery discharge. Its battery settings remain 1.2/1.2 kW. These assumptions do not establish product performance or accessible circuits. `zero_credit` removes credit from all incremental meter exports, including displaced rooftop exports. `zero_export` retains the same billing channel but curtails new residual PV; its physical exports differ.

Source: [`data/portable_solar_storage.json`](../data/portable_solar_storage.json), `scenarios[id=ID].annual_savings_usd` and `present_2026_nbt_sensitivity.cases.CASE.scenarios.ID.annual_hardware_signed_ledger_delta_usd`. Here `CASE` is either `NBT00_delivery_generation_cea_bonus` or `NBT00_delivery_cea_bonus_only`; corresponding `NBT26` rows are equal. The block covers all 117 scenarios, nine canonical references, and 138 marginal pairs. It reprices saved dispatch without NBT optimization.

**Credit-limit diagnostics do not settle bills.** Every baseline, scenario, and reference reports annual/monthly delivery and generation charge/credit pools, component excesses, negative months, and net-export flags. The CEA bonus joins generation only for diagnostics; PCIA remains outside both pools. These modeled results show no negative month, pool excess, or net-export flag. That result does not prove credit availability across actual billing or relevant periods.

Current NBT permits credits against corresponding volumetric charges, excluding NBC and fixed charges. SDG&E carries eligible credits forward during NBT service. CEA terms describe annual remaining-credit forfeiture and separate net-surplus settlement. The model applies neither provider's credit banks, relevant periods, floors, nor net-surplus compensation. Calendar months are not established billing cycles. [NBT, SC 3](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=1064&utilId=SDGE), [CEA terms](https://thecleanenergyalliance.org/wp-content/uploads/2024/03/CEA-Solar-Impact-Plan-Terms-and-Conditions-Adopted-2024_01.pdf)

The block keeps `payable_bill_established`, `actual_tariff_accuracy_established`, and `settlement_credit_limits_applied` false. Its `economics` and diagnostic `nsc_usd` remain null. No NBT price ceiling, NPV, payback, or future purchase date follows. `unavailable_scenarios.post_nem_adoption.annual_savings_usd` remains null because future tariffs, equipment prices, and supported connections remain unknown.

## 10. Physical flows and monthly bills are visible

The generic `battery_3.84kwh` case illustrates source accounting. Its annual modeled charges are **1,296.25 kWh from the grid** and **675.99 kWh from existing solar**. It serves **1,676.40 kWh**, with **295.84 kWh conversion loss** plus **87.60 kWh continuous AC standby**. These are modeled flows, not measured product performance.

Its modeled equivalent full cycles are **1.30/day**. Its peak import rises from **17.62 to 17.71 kW**. The 13.5 kWh scheduled case reaches **21.47 kW**. Cheap-hour charging does not prove service headroom. An electrician needs the actual simultaneous loads and charging topology.

| Bill component, generic 3.84 kWh case | Modeled annual saving; negative means added cost |
|---|---|
| `delivery_usd` | $360.88 |
| `generation_usd` | $309.73 |
| `pcia_usd` | -$16.63 |
| `nbc_usd` | $5.43 |
| `fixed_usd` | $0.00 |

PCIA is the power charge indifference adjustment. NBC means non-bypassable charges. The NBC row uses positive physical interval net, including physical exports that receive no credit. Exact billing-replication limits remain as stated in §4. The unchanged daily electric charge and gas costs do not disappear through storage.

### Monthly modeled electric bills: comparison, not statement totals

The endpoints are partial calendar months. All scenarios' complete bill components, physical/credited exports, charging sources, cycles, curtailment, and peak imports appear in the JSON monthly records.

| Calendar month | After free fix, before hardware | Generic 3.84 kWh battery |
|---|---|---|
| 2025-11 | $42.47 | $35.72 |
| 2025-12 | $344.48 | $295.94 |
| 2026-01 | $313.92 | $263.33 |
| 2026-02 | $230.37 | $188.20 |
| 2026-03 | $215.99 | $164.12 |
| 2026-04 | $141.77 | $94.25 |
| 2026-05 | $130.59 | $87.81 |
| 2026-06 | $263.59 | $200.99 |
| 2026-07 | $305.09 | $242.03 |
| 2026-08 | $454.63 | $386.44 |
| 2026-09 | $415.92 | $346.71 |
| 2026-10 | $545.08 | $472.07 |
| 2026-11 | $214.29 | $181.17 |

Synthetic tests cover conservation, reserve/power/shared caps, empty/full batteries, absent load/generation, simultaneous meter channels, annual SOC, DST, missing inputs, and controller overlap. The generator fails on absent required evidence or failed production checks. Reproduction commands and pipeline gates appear in [TECHNICAL.md](../TECHNICAL.md). A successful model run does not establish product eligibility or measured circuit performance.

## 11. Financial sensitivity: ceilings precede the missing quote

For annual hardware saving `S`, the pre-cost ceiling for `N` years is `sum(S × 0.99^(y−1) / 1.05^y, y=1..N)`. NPV subtracts the complete initial cost and discounted future ownership costs. Simple asset payback divides complete hardware cost by hardware-only annual saving. Marginal payback uses only the increment's cost and saving. These are distinct from package savings that include free behavior.

The [IRS](https://www.irs.gov/credits-deductions/residential-clean-energy-credit) states that property placed in service after December 31, 2025 does not qualify for homeowner Section 25D. This study uses **zero federal homeowner credit**. Other incentives, VPP eligibility/value, and monetary backup value remain unknown. No credit fills the quote gap.

### Assumed complete-cost ladder for `battery_3.84kwh`

These are assumed costs, not quotes. Higher rungs also show cost-overrun exposure.

| Assumed complete installed cost | Simple asset payback | 5-year NPV | 10-year NPV |
|---|---|---|---|
| $1,000.00 | 1.52 years | $1,801.12 | $3,888.31 |
| $2,500.00 | 3.79 years | $301.12 | $2,388.31 |
| $5,000.00 | 7.58 years | -$2,198.88 | -$111.69 |
| $7,500.00 | 11.37 years | -$4,698.88 | -$2,611.69 |

### Hypothetical tariff and availability stresses

The tariff stresses rebill both baseline and hardware flows. They scale non-super-off-peak delivery/generation spreads around the same-season super-off-peak rate. They keep physical schedule flows, NBC, PCIA, and fixed charges unchanged. They are not future rate forecasts.

| Spread relative to frozen case | Annual saving | 5-year ceiling | 10-year ceiling |
|---|---|---|---|
| 0.5× | $309.35 | $1,314.08 | $2,293.24 |
| 0.75× | $484.38 | $2,057.60 | $3,590.77 |
| 1.25× | $834.44 | $3,544.64 | $6,185.84 |

An 80% cashflow availability assumption lowers the generic 3.84 kWh ceilings to **$2,240.90/$3,910.65** for five/ten years. A separate physical scenario disconnects the battery for each month's first three days. It saves **$593.75/year**; this is not the same operation as a cashflow multiplier.

At fixed 3.84 kWh, reserve assumptions of 10/20/30% give **$735.63/$659.41/$576.00 per year**. Efficiency assumptions of 80/85/90% give **$624.02/$659.41/$693.01**. Standby assumptions of 0/10/30 W give **$690.04/$659.41/$596.59**. None substitutes for measured hardware losses.

Solar-only, grid-only, and mixed charging give **$435.35/$758.35/$659.41 per year** for that case. A simple mixed controller can perform worse than grid-only because it diverts credited exports and follows different charging priorities. This is a controller result, not a claim that solar charging is intrinsically inferior.

### The 2030 transition needs a cost case, not an assumed shutdown

Assume hypothetical 2027 commissioning. Continued lawful operation without extra cost keeps the generic 3.84 kWh ceilings at **$2,801.12/$4,888.31**. An assumed $500 compliance cost in year four lowers them to **$2,389.77/$4,476.96**. An assumed $1,500 cost lowers them to **$1,567.07/$3,654.25**.

These cases continue operation. Neither cost is a quote or legal determination. Restricted operation, delayed adoption, future tariffs, and possible later obligations remain scenario questions. The sunset creates uncertainty; it does not establish a present extra approval requirement or known future compliance cost. A purchaser can weigh that uncertainty without a guaranteed post-2029 outcome.

### Complete quote template: all rows remain open

| Cost group | Quote lines needed | Status |
|---|---|---|
| Equipment and PV | Exact inverter/batteries, panels, mounts, ballast/roof work, weather protection, approved connectors/cables | Equipment advertisements only; complete configuration unknown |
| Electrical connection | Receptacle/circuit work, transfer/inlet/panel/Gateway, CTs, monitoring, grounding, service/code repairs | Design and electrician quote absent |
| Delivery and commissioning | Freight, tax, labor, design, permits, inspection, setup, functional checks | Unknown |
| Ongoing ownership | Subscription fee, financing/interest, maintenance, downtime, insurance implications, battery replacement | Unknown |
| Service and transition | Warranty shipping/labor, removal/reinstallation, integration repair, 2030 compliance/retirement | Unknown |

The tables give conditional break-even installed-price ceilings before unknown ownership costs. A quote is not needed to calculate these ceilings. A supported product-specific ceiling still needs the applicable load access, performance, billing, and ownership-cost assumptions. Actual installed cost, asset payback, and NPV need a complete quote. An equipment advertisement alone does not establish positive installed NPV. Backup willingness-to-pay belongs in a separate owner decision.

## 12. Backup: assume no existing rooftop recharge

The [IQ7X U.S. datasheet](https://enphase.com/sites/default/files/2021-05/IQ7X-DS-EN-US.pdf) describes grid-interactive equipment. No checked source establishes this array's approved island, compatible grid profile, restart/curtailment control, or permitted PV-to-battery ratio with a candidate EcoFlow system.

The [Gateway FAQ](https://us.ecoflow.com/products/smart-gateway) describes indirect existing-PV use and conditional PV integration. It does not prove this exact IQ7X system recharges a battery during an outage. The base backup case therefore has **zero existing-rooftop production during outages**. Dedicated new DC panels are a separate cost/yield case.

STREAM's branch-circuit connection does not power ordinary home outlets during an outage. Its directly connected appliance transfer can take three seconds; it is not a UPS. [STREAM manual, appliance supply](https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1753783795065/EcoFlow%20STREAM%20Ultra_User%20Manual.pdf)

The generic 3.84 kWh model lasts **9.14 hours at a constant 300 W**, from full charge down to its 20% reserve. The preserved reserve alone lasts **2.28 hours** if outage operation overrides the reserve floor. Both include assumed 10 W standby and conversion loss, without solar recharge. These are constant-load calculations, not refrigerator measurements or household outage promises.

Which household circuits work, their surge needs, overnight/cloudy/multi-day runtime, and the owner's desired duration remain **not determined**. They need measured selected circuits, a supported transfer design, outage-weather assumptions, and a stated reserve policy. A portable battery with appliance cords does not create a rooftop microgrid.

## 13. Conditional selected-appliance pilot: measure before purchase

**First measure one selected appliance's input energy and startup demand if an appliance-specific comparison is wanted.** Choose a supported direct-output connection only. Do not backfeed an ordinary receptacle. A household-wiring pilot first needs an electrician-reviewed connection concept and applicable electrical, permit, isolation, circuit, and service checks. Utility interconnection requirements depend on the topology and any statutory exemption.

The following is a proposed measurement protocol for a later justified pilot. The desk evaluation can recommend waiting without a battery purchase or completed pilot. The issue's matched-baseline field comparison remains conditional and unexecuted:

1. Record the chosen load, owner-required backup duration, spending limit, meter accuracy, surge demand, and normal duty cycle. Keep raw appliance traces private. Use a borrowed or returnable supported unit only after compatibility checks and an owner decision to proceed.
2. Meter at least 14 representative baseline days with the free EV fix already applied. Record appliance energy by tariff period, occupancy/use, and weather where relevant. Keep the appliance's service unchanged.
3. Meter at least 14 matched battery days. Record AC charging input, delivered appliance output, idle consumption, SOC endpoints, reserve, outages, and failed service. Record firmware/app versions, exact ports, charge power, schedule, and subscription. Use interval energy plus a suitable surge measurement.
4. Check the schedule with internet available and absent. Check reserve enforcement, output memory, recovery, and supported outage transfer. Do not accept a control result that stops the selected appliance's needed service. Restore equal SOC for the energy comparison or account for its change.
5. Rebill matched selected-load energy with measured losses and existing-PV opportunity cost. Accept a purchase case only if lawful connection, service/backup targets, schedule behavior, complete quote, and positive cost-adjusted NPV all pass. Stop the case if any remains unproved.

The 14-day periods are protocol minimums, not proof of annual representativeness. Extend measurement if seasons, occupancy, or workload differ. Select matched days by these factors and tariff period; do not multiply one favorable day into an annual claim. Apply the result only to measured load coverage. Whole-house savings remain unavailable for an appliance-only pilot.

## 14. Dated source register and quality limits

Entries were checked on 2026-10-22. The law/effective-date, STREAM manual, STREAM/DP3/DPU price/stock, IRS, and NBT/CEA sources were rechecked on 2026-10-23. The precise NEM-ST storage/SGIP statement retains its 2026-10-22 check. The European equipment comparison and its US battery prices use October 24, 2026 observations. Statute text, current tariffs, manuals, advertisements, and measured household performance have different authority.

### Regulatory and settlement sources

| Source | Version/date evidence | Supports; limitation |
|---|---|---|
| [Official SB 868 endpoint](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB868), [chaptered mirror](https://legiscan.com/CA/text/SB868/2025), [Governor](https://www.gov.ca.gov/2026/09/30/governor-newsom-issues-legislative-update-9-30-2026/) | Chapter 985; September 30, 2026 | Final text fallback disclosed; official endpoint inaccessible |
| [Secretary of State](https://www.sos.ca.gov/administration/bill-chapters) | General effective-date rule | January 2027 inference; no household interpretation |
| [NEM-ST](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=871&utilId=SDGE), [Rule 21](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=96&utilId=SDGE) | Current compiled PDFs; relevant sheet dates stated above | Existing tariff pathways; no established exact SB 868 household treatment |
| [CEA Personal Impact](https://thecleanenergyalliance.org/personal-impact/) | Current program page | Existing settlement terms; no new-device compensation determination |
| [Solar Billing Plan](https://www.sdge.com/solar/solar-billing-plan), [export pricing](https://www.sdge.com/solar/solar-billing-plan/export-pricing), [NBT tariff](https://tariffsprd.sdge.com/view/tariff/?bookId=ELEC&tarfKey=1064&utilId=SDGE) | Current pages and compiled NBT, SC 3; checked 2026-10-23 | EV-TOU-5 assignment, hourly components, separate credit pools and SDG&E carryforward; signed proxy does not implement settlement |
| [CEA Solar Impact](https://thecleanenergyalliance.org/solar-impact/), [terms](https://thecleanenergyalliance.org/wp-content/uploads/2024/03/CEA-Solar-Impact-Plan-Terms-and-Conditions-Adopted-2024_01.pdf) | Current page; PDF header: adopted October 2023; filename: 2024_01; checked 2026-10-23 | One-cent bonus, annual remaining-credit forfeiture and separate surplus settlement; generation-component interpretation remains unresolved |
| [IRS credit guidance](https://www.irs.gov/credits-deductions/residential-clean-energy-credit) | Current guidance | Zero homeowner 25D base case; no other incentive approval |

The tariff viewer provides the public access point. Its public API supplied the compiled PDFs when the viewer did not expose text. Use the current compilation rather than a stale search-result tariff.

### Product and installation sources

| Source | Version/date evidence | Supports; limitation |
|---|---|---|
| [UL framework](https://www.ul.com/news/ul-solutions-debuts-testing-and-certification-framework-safer-plug-solar-across-united-states), linked NRTL directories | UL news January 8, 2026; directory checks dated above | Certification scope matters; no exact candidate certificate established |
| Manufacturer-hosted U.S. manuals in §6 | Document/export dates in the equipment table | Models, ratings, connection/control limits; no measured loss curve or site approval |
| U.S. product pages and `.js` endpoints in §6 | Live snapshot on research date | Advertised exact variants/prices/availability; no delivered quote |
| [Warranty](https://us.ecoflow.com/pages/warranty-policy), [remote support terms](https://us.ecoflow.com/pages/live-installation-terms-conditions) | Warranty updated October 20, 2025 | Coverage/exclusions and remote-only scope; installed service costs unknown |
| [Gateway FAQ](https://us.ecoflow.com/products/smart-gateway), [IQ7X datasheet](https://enphase.com/sites/default/files/2021-05/IQ7X-DS-EN-US.pdf) | Current FAQ; manufacturer datasheet | Connection constraints; no approved outage-PV design for this household |
| European and US manufacturer variants in the [equipment comparison](#european-equipment-as-a-proxy-for-future-us-designs) | Prices checked October 24, 2026; exact URLs in `portable_equipment.json → sources` | Dated component prices and product ratings; US adaptations and installed costs remain assumptions or unknown |
| [ECB reference](https://www.ecb.europa.eu/stats/shared/pdf/eurofxref.pdf?b76aa72c1bf4af718c0ae9a47c6b4704=) | October 23, 2026 reference; checked October 24 | Currency conversion only; no regional price forecast |

Large DP3/Ultra X PDFs exceeded the web reader's size limit; the manufacturer PDF copies supplied searchable text. The IQ7X endpoint returned 403 to the web reader. These access limits do not support additional compatibility claims. Model results remain reproducible repository calculations, not certification evidence.

## Decision comparison: price the accessible storage and each added component

The following comparison assumes supported whole-meter access under the generic schedule. The DPU-shaped two-battery case saves $1,841/yr at an advertised $6,199. The higher-output Ultra X-shaped case saves $1,841/yr at $7,999. Their nearly equal savings give little bill-savings reason to pay for the extra output under this schedule.
The DPU connection and measured eligible load decide whether that comparison applies. Request a complete supported-storage quote if whole-meter access and these controls are feasible. If only a selected appliance is accessible, measure that appliance first. The evaluated US STREAM Ultra has a small budget and unavailable stock. Its separate feed-in case differs from the generic combined system and the European STREAM Ultra X proxy.

The [European equipment comparison](#european-equipment-as-a-proxy-for-future-us-designs) tests a future feed-in route with its own output caps and evening schedule. Keep its cost assumptions and savings separate from this whole-meter comparison. A purchase still needs a supported design. The joint home-storage cases remain in §9.

### Equal operating assumptions, separate connection tracks

Keep the existing rooftop after the free schedule change as the no-purchase baseline. These hardware-only deltas exclude the free saving. Storage uses the simple schedule, 20% reserve, 85% round-trip efficiency and 10 W standby per controller. Portable discharge shares the 0.8 kW cap with added PV; home discharge keeps its separate limit. Whole-meter load access is an assumption. These are conditional cost ceilings before ownership costs, not supported product offers.

| Scenario | Saving/year | Five-year total initial-cost ceiling | Ten-year total initial-cost ceiling |
| --- | --- | --- | --- |
| `pv_0.8kw_credited` | $474.46 | $2,015.45 | $3,517.21 |
| `pv_0.8kw_zero_credit` | $107.35 | $456.01 | $795.80 |
| `battery_power_0.8kw` | $597.76 | $2,539.21 | $4,431.24 |
| `combined_0.8kw_credited` | $1,055.12 | $4,482.06 | $7,821.76 |
| `combined_0.8kw_zero_credit` | $743.19 | $3,157.02 | $5,509.39 |
| `large_13.5kwh_11.5kw` | $1,929.66 | $8,197.03 | $14,304.85 |
| `large_27kwh_11.5kw` | $2,438.23 | $10,357.40 | $18,074.96 |

Home-storage and receptacle-PV are different connection tracks. The canonical price-aware/no-standing-reserve purchase result stays separate. A standing-reserve exploratory delta cannot be added to canonical savings. Five-/ten-year ceilings assume continued operation throughout the horizon.

Price panels against their own saving. After matched 0.8 kW portable output, panels add $457/yr with hypothetical extra credit or $145/yr without it. Their five-/ten-year extra-cost ceilings are $1,943/$3,391 or $618/$1,078, respectively. The supported export treatment and measured placement yield decide which panel budget applies. The AC-coupled proxy clips production before storage. These budgets exclude direct-DC clipping recovery. Exact equipment topology remains unproved.
After 27 kWh home storage plus credited PV, portable storage adds only $14 to $44/yr. Its own ten-year extra-cost ceiling is $106 to $326. Controller priority sets this range; it is not uncertainty bounds. Price each addition separately; standalone savings cannot be added.
The DPU-shaped second battery adds $786/yr. Its advertised $2,000 increment leaves $1,339 at five years or $3,828 at ten years before other costs. The model holds connection and power assumptions constant. An installed expansion still needs a quote.

### Equipment-only allowances and ownership exposure

The DELTA rows are separate storage alternatives with a supported appliance, transfer or home-storage connection. They establish neither SB 868 plug-in-PV qualification nor an exception to its aggregate AC cap. Applicable rules depend on actual topology. Battery-only SB 868 qualification remains undetermined.

These eight exact variant observations date to October 23, 2026. The model IDs describe generic control, load-access and loss hypotheses. The larger cases assume 1.8 kW charging. Bare equipment and connection-hardware bundles remain separate. None includes a full installation quote.

| Advertised variant | Generic scenario | Equipment floor | Five-year remaining allowance | Ten-year remaining allowance |
| --- | --- | --- | --- | --- |
| [STREAM; default feed-in](https://us.ecoflow.com/products/stream-ultra.js) | `stream_single_default_360w` | $1,399 | -$321.59 | $481.22 |
| [STREAM; conditional feed-in](https://us.ecoflow.com/products/stream-ultra.js) | `stream_single_conditional_800w` | $1,399 | -$157.49 | $767.60 |
| [DP3; bare equipment](https://us.ecoflow.com/products/delta-pro-3-portable-power-station.js) | `large_4.096kwh_4kw` | $2,799 | $175.41 | $2,391.71 |
| [DPU; bare equipment](https://us.ecoflow.com/products/delta-pro-ultra.js) | `large_6.144kwh_7.2kw` | $4,199 | $281.61 | $3,620.22 |
| [DPU + Smart Home Panel 2](https://us.ecoflow.com/products/delta-pro-ultra.js) | `large_6.144kwh_7.2kw` | $5,499 | -$1,018.39 | $2,320.22 |
| [DPU; two batteries, no panel](https://us.ecoflow.com/products/delta-pro-ultra.js) | `large_12.288kwh_7.2kw` | $6,199 | $1,620.96 | $7,447.81 |
| [Ultra X; bare equipment](https://us.ecoflow.com/products/delta-pro-ultra-x.js) | `large_12.288kwh_12kw` | $7,999 | -$178.54 | $5,648.68 |
| [Ultra X + Smart Home Panel 3](https://us.ecoflow.com/products/delta-pro-ultra-x.js) | `large_12.288kwh_12kw` | $10,999 | -$3,178.54 | $2,648.68 |

The remaining allowance pays for every omitted connection, tax, freight, labor, service and ownership cost. Negative allowances remain negative. STREAM is unavailable in the dated observation. Its default/conditional output cases do not establish a qualifying system certificate or supported access to both service legs.

The U.S. warranty policy, checked October 23, 2026, gives STREAM units ten years. DP3/DPU/Ultra X inverter/batteries receive five years; bundled panel accessories have separate terms. Warranty duration does not establish equipment life or eliminate shipping, service and reinstallation exposure. [Manufacturer policy](https://us.ecoflow.com/pages/warranty-policy).

`decision_support.ownership_stresses.cases` contains four candidate hypotheses, annual fees of $0/$50/$100, year-six service costs of $0/$500/$1,500, and five-/ten-year horizons. These are assumptions without failure probabilities. Annual fees apply at each year end. A year-six cost enters only the ten-year horizon. Actual installed cost, payback and NPV remain null.

### Operating and monthly explanation

The matched portable-only case buys 1,279 kWh of grid charging and diverts 528 kWh of existing solar. It delivers 1,536 kWh, loses 271 kWh in conversion and uses 87.6 kWh in standby. Annual imports are 22,866 kWh and physical/credited exports are 9,422 kWh. Delivered energy is not dollar saving.
With panels and no extra credit, the battery charges from 1,267 grid, 331 existing-solar and 164 new-solar kWh. It delivers 1,498 kWh, loses 264 kWh and uses 87.6 kWh in standby. The model records 22,602 kWh of imports and 10,808 kWh of physical exports. Only 9,619 kWh receive credit.
In these five cases, cheap-hour charging does not cut the annual peak. The no-hardware peak is 17.62 kW. The table shows tariff-season contributions. The [report's operating comparison](https://littledog-inds.github.io/SDGE-Analysis/#balcony-operating-results) shows each hardware peak. Summer and winter together cover the observation year, not weather uncertainty.

| Scenario | Summer saving contribution | Winter saving contribution |
| --- | --- | --- |
| `battery_power_0.8kw` | $306.49 | $291.27 |
| `combined_0.8kw_zero_credit` | $390.33 | $352.87 |
| `combined_0.8kw_credited` | $552.57 | $502.55 |
| `large_13.5kwh_11.5kw` | $1,033.13 | $896.53 |
| `home_13.5kwh_combined_0.8kw_zero_credit_home_first` | $1,235.18 | $1,006.00 |

All thirteen monthly differences appear in `decision_support.operating_cases[].monthly_savings_usd`. They subtract each hardware bill from the matching post-free-fix bill. The partial November 2025 and November 2026 buckets stay separate. The annual sum includes both; neither bucket is annualized. Tariff seasons use `rates.SUMMER_MONTHS`. Display rounding can leave a cent difference.

For the separate generic 3.84 kWh/1.2 kW storage case, solar-only/grid-only/mixed charging saves $435/$758/$659/yr. Grid-only beats this simple mixed policy because charging priorities and forgone export credits matter. It does not prove that grid-only is best for every controller or connection.
For that same standalone case, reserve from 10% to 30% changes saving from $736 to $576/yr. Standby from 0 W to 30 W changes it from $690 to $597/yr. The model changes one input at a time. These cases do not measure combined losses or joint-system results. Measure actual losses and controls before a product quote.
Present-NBT repricing gives the matched portable-only row $753 to $779 and credited PV-only $126 to $175 in annual signed ledger deltas before settlement. It reprices the whole account's unchanged flows, including existing rooftop exports. It does not optimize NBT dispatch or establish payable-bill savings, an NBT price ceiling, NPV or payback. NEM retained with no extra credit is a different case.
The 3.84 kWh portable runtime example gives 9.14 hours at a constant 300 W from full charge to reserve, or 2.28 hours from the reserve if outage control releases it. It includes assumed standby and conversion loss with zero rooftop recharge. These are arithmetic runtimes, not measured appliance or household outage coverage. Supported outlets, transfer design and measured startup demand decide which loads work.

The retained tariff-spread, physical downtime, PV-shape and compliance-cost results in §§9–11 remain separate sensitivities. They do not establish a joint adverse-case outcome, measured site yield, or a future tariff forecast.

### Illustrative evening output: power, energy and tariff arithmetic

For qualifying receptacle PV, the statutory 1.2 kW aggregate AC limit applies per dwelling. More battery capacity extends duration; it does not raise that limit. The qualification conditions remain separate from this illustration.

1.2 kW is instantaneous power. Held from 4pm to midnight for 8 hours, it delivers 9.6 kWh. That includes 6 kWh in on-peak and 3.6 kWh in off-peak. The table gives illustrative frozen June 2026 tariff arithmetic.

| Season | Avoided purchases/day | Grid recharge/day | Net/day before standby and equipment |
| --- | --- | --- | --- |
| summer | $7.05 | $1.41 | $5.64 |
| winter | $5.50 | $1.44 | $4.06 |

At 85% round-trip efficiency, grid recharge needs 11.29 kWh. A full starting battery needs 13.02 kWh nominal capacity to reach 20% reserve under symmetric losses, before standby. Thirty identical days repeat to $169.13 in summer or $121.89 in winter. This is not an annual forecast.
These values need the full output to replace eligible grid imports in every quarter-hour, a full starting battery, and no outage. Charging power and duration feasibility remain unestablished. Monthly NEM netting, rooftop generation and home storage can reduce marginal value. Solar charging has forgone export value. This example excludes standby and all equipment/ownership costs; it proves no product eligibility.

Source: [`data/portable_solar_storage.json`](../data/portable_solar_storage.json), `decision_support` schema 1 and the exact original scenario IDs above. The common comparison, catalog allowances, monthly accounts, matched increments and evening example use stored generator results. Source URLs and observation dates remain in each catalog record. The report readers check the stored results against complete bills and financial identities before render. No new physical scenario or selected-load forecast follows from this synthesis.

## 15. Acceptance map: retain the issue's full criteria

**Incomplete means the full criterion remains open**, even when this study completes useful parts. “Achieved” below applies only to the complete criterion as written. A model assumption never completes a hardware or site requirement.

### Regulatory and hardware evidence

| Issue criterion | State | Evidence or exact missing input |
|---|---|---|
| Final law, effective date, sunset, aggregate limit, notification; unresolved interpretations stated | **Achieved as documented research, with disclosed text fallback** | §3 and source register; recheck official text before deployment |
| Every candidate classified for exact use/connection; appliance versus parallel separated | **Achieved as an evidence classification** | §5; qualifying candidate status remains not determined, not eligible |
| NEM/CEA treatment and expansion headroom, or prevent purchase while open | **Achieved through purchase deferral** | WAIT recommendation remains. Compensation cases are conditional; conventional expansion needs capacity-method/history/load evidence. Original rooftop records and an individualized utility letter are not SB 868 eligibility conditions |
| Exact U.S. model, listing scope, configuration, controls, dated price/stock, full installation cost | **Incomplete** | §6 documents models/manuals/prices; exact system certificate, firmware tests, complete configuration and installed quote absent |
| Code versus interconnection distinction; electrician-reviewed household-wiring concept before pilot | **Distinction stated; pre-pilot condition unmet** | No household-wiring pilot is underway. An electrician-reviewed diagram and applicable circuit/service/phase/code/permit checks remain necessary before that type of pilot |

### Model and economics

| Issue criterion | State | Evidence or exact missing input |
|---|---|---|
| Baseline/reference reproduction; window, rates, hashes, limitations | **Achieved for the implemented model** | §7; artifact `baseline`, `provenance`, `canonical_no_reserve_benchmarks`; historical residual and exact billing-replication limits stay disclosed; bill evidence supports positive physical interval-net NBC |
| Solar-only, storage-only, combined, selected-load, larger options; standalone/incremental savings | **Incomplete** | Generic families, joint home/balcony cases, and matched increments exist; real selected-appliance/circuit interval energy, surge, access and wiring are absent |
| Conservation, SOC/reserve, charge/discharge/shared caps, annual balance; losses/standby counted | **Achieved for stated interval assumptions** | Model and synthetic tests; measured losses, subinterval flows and real controller performance remain separate unknowns |
| Monthly bills/flows/self-use/sources/cycles/peaks/curtailment/runtime/installed cost/payback/NPV | **Incomplete** | JSON carries modeled accounts and conditional runtime; actual circuit runtime, complete quote, ownership costs, installed payback/NPV absent |
| Missing inputs/DST/zero generation/no load/full-empty/net-credit/simultaneous flows/two-controller tests; byte identity | **Achieved for the model** | Synthetic suite and deterministic generator checks; independent project gates remain needed before publication |

### Decision and pilot

| Issue criterion | State | Evidence or exact missing input |
|---|---|---|
| Buy/pilot/wait/do-not-buy decision with reasons/dependencies | **Achieved** | WAIT for grid-parallel; conditional direct-appliance measurement only; §§1–6 and 13 |
| Maximum worthwhile installed price; each battery/panel increment | **Partly achieved** | Conditional discounted ceilings and increments, including matched joint packages and complete-cost assumptions, exist in §§8–11 without a quote. Supported product-specific ceilings need load/loss/connection evidence and ownership-cost assumptions |
| If justified, pilot with meters/reserve/control/load/success criteria and matched baseline | **Conditional and unexecuted** | Proposed protocol in §13; selected load, duration/budget, exact unit, completed metering and control tests absent. A pilot is not an unconditional prerequisite to a desk recommendation to wait |
| Backup priced separately; circuits established; no unsupported rooftop recharge | **Incomplete** | No rooftop recharge assumed; owner backup value, essential circuits/surges, supported transfer/PV design and outage evidence absent |
| Report/glossary/consistency updates only after study supports claims | **Conditional model results published; purchase recommendation deferred** | The report links the standalone/joint comparisons and states their limits. Exact product eligibility, circuit access, performance, and complete costs remain open; no purchase recommendation follows |

### Additional requested comparisons: present sensitivity and remaining gaps

| Comparison | Exact missing evidence |
|---|---|
| Site-specific south/west/shade/seasonal PV | Chosen placement, measured shade/horizon, orientation/tilt, permitted mounting, appropriate irradiance/yield model |
| Daylight EV or flexible appliances before storage | Vehicle presence, charging sessions, appliance flexibility and measured schedules |
| Adoption after NEM grandfathering | Present-2026 fixed-flow NBT sensitivity is complete in §9 and `present_2026_nbt_sensitivity`. Actual delayed-adoption value stays null: future tariff, equipment price, and supported connection remain unknown |
| Real control interaction and split-phase access | Circuit/leg/CT diagram, supported controller topology, transient/feedback and offline tests |
| Measured equipment and multi-day backup | Usable AC capacity, loss/standby curves, reserve behavior, essential-load traces, surge and outage-weather/design evidence |

**Next action: record the name of one appliance to meter.**
