# AS7843 GitHub research 同步包（待上传 milo-dev-tools/scoreip-ip-risk-checker research/）

建议文件名：`research/as7843-charter-spectrum-ip-range-mapping.md`
分支图：`files/as7843-structure-2026-12-17.png`（alt 见下）

---

# Charter / Spectrum AS7843 IP Range Mapping

Full report: https://www.scoreip.net/news/charter-spectrum-as7843-ip-range-mapping-65-residential-by-ptr-sampling-business-and-infrastruct/

- AS7843 is a mixed backbone + access network. Operator classification stays Telecom/broadband; whole-network usage stays Auto.
- PTR sampling (208 samples, sample-weighted): about 65% residential broadband. Residential segments carry `*.res.spectrum.com` reverse DNS; `*.biz.spectrum.com` indicates business, `*.inf.spectrum.com` infrastructure.
- Five residential /24 segments verified by full PTR coverage and labelled as residential broadband: 71.74.52.0/24, 71.74.53.0/24, 71.74.179.0/24, 71.74.184.0/24, 76.92.70.0/24.
- A separate static proxy deployment of 31,229 IPs sits inside 9.236.0.0/16 (122 of 123 /24 blocks nearly full, ports 8000/65535, no PTR). These were labelled individually as confirmed proxies; the ASN as a whole was not labelled proxy.
- Note: 71.64.0.0/12 contains more-specific announcements from regional Spectrum ASNs, so longest-prefix match decides the origin ASN.

![Diagram splitting AS7843 into residential PTR segments, business/infrastructure segments, and the 9.236.0.0/16 static proxy deployment, each with its labelling decision.](as7843-structure-2026-12-17.png)

Disclosure: maintained by Milo, who works on ScoreIP.
