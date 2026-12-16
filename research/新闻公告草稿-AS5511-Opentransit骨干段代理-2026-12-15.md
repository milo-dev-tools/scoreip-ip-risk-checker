# Orange Opentransit (AS5511): Backbone Segments Sold as Static Residential Proxies

AS5511 is Orange's international IP backbone — Opentransit, a Tier-1 wholesale network. It has no home subscribers; Orange's French consumer broadband runs on AS3215. PeeringDB lists AS5511 as an NSP with global scope, and Orange sells it through its wholesale division.

Yet AS5511 addresses are marketed to proxy buyers as French home connections. At least four proxy retailers openly sell AS5511 static ISP proxies, advertising them as residential lines in France. The addresses sit on backbone segments with geofeed entries that make them look like local ISP space.

The traffic agrees with the retailers, not with the residential label. In network-wide scan data, AS5511 shows about 125,000 active addresses, and 46% of them run SOCKS5 proxies — 58,063 addresses. SOCKS5 accounts for 93% of all observed service records on the ASN. The largest country concentrations are the United Kingdom and France, followed by the United States, Germany, South Korea and South Africa — a footprint no French access network produces.

This is not Orange selling proxies. It is downstream and leased backbone space being repackaged as residential. The distinction matters for risk scoring: an AS5511 address labelled "residential broadband" inherits trust it has not earned.

ScoreIP has reclassified AS5511 from telecom/broadband to datacenter/cloud, and treats its proxy segments at segment level. AS3215, Orange's actual consumer network, remains classified as residential broadband.

[证据图1: PeeringDB AS5511 记录，NSP/Global]
[证据图2: 代理零售商 AS5511 静态 ISP 代理在售页面]
[证据图3: Orange Wholesale 官网 Opentransit 介绍]
