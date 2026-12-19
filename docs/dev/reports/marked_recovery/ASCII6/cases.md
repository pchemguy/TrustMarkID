# ASCII6 wrong IDs

[Type report](README.md) | [Case data](wrong.csv)

Expected and recovered values are JSON strings. Errors compare the original 96 protected positions with the model decisions. Distance compares those decisions with the recovered codeword. A retained row passes both proposed checks. The version field contains all four raw bits.

## PNG

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25008719 | BCH_4 | <code>"7KXJUQKMVQ"</code> | ASCII5 | <code>"ZPWRQQXHLUQYND"</code> | <code>0011</code> | 28 | 3/3 | no |
| 25003211 | BCH_3 | <code>"6YFZIHGEXAC"</code> | ASCII5 | <code>"SXMAUYQYEWQAQ"</code> | <code>0011</code> | 23 | 3/3 | no |
| 25005095 | BCH_3 | <code>"4FCBSODYWBB"</code> | ASCII6 | <code>"4DC@QO@-&#95;BR"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25008139 | BCH_3 | <code>"0DKONZZGDAI"</code> | ASCII6 | <code>" BO.N&#91;Z'DAI"</code> | <code>1011</code> | 9 | 3/3 | no |
| 25008371 | BCH_3 | <code>"1DHUILOLSJA"</code> | ASCII5 | <code>"M&#93;ECKMV&#91;&#93;SEO"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25008803 | BCH_3 | <code>"1CWHQSWSDFJ"</code> | ASCII6 | <code>"9AWI1WV&#91;DFJ"</code> | <code>0011</code> | 5 | 3/3 | no |

## JPEG 75

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25006379 | BCH_5 | <code>"5SYKGZKOA"</code> | ASCII6 | <code>"U39KGPKKB"</code> | <code>0101</code> | 9 | 5/5 | no |
| 25000359 | BCH_4 | <code>"7FJSJRLJEY"</code> | ASCII6 | <code>"7&amp;JSNPLXUY"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25004351 | BCH_4 | <code>"1RZVGUCXBO"</code> | ASCII6 | <code>"A!XREUCHBD"</code> | <code>0011</code> | 16 | 3/3 | no |
| 25000203 | BCH_3 | <code>"8JIHSLKCVDY"</code> | ASCII5 | <code>"HZGNUYTKNLAL^"</code> | <code>0011</code> | 23 | 3/3 | no |
| 25002971 | BCH_3 | <code>"7DDLBHFIWOV"</code> | ASCII5 | <code>"K&#93;DRYBNIUUOJ&#91;H"</code> | <code>1111</code> | 10 | 3/3 | no |
| 25006075 | BCH_3 | <code>"0UBGQKVWHSA"</code> | ASCII6 | <code>"9UD'1KV;HVA"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25006571 | BCH_3 | <code>"4PMWTXDXJCM"</code> | ASCII7 | <code>")Bn}&lt;&#36;Qj&#92;f"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25009463 | BCH_3 | <code>"6HSLTLBFTCE"</code> | ASCII5 | <code>"&#91;JGNQD&#92;&#92;HM&#91;OCTQ"</code> | <code>1011</code> | 14 | 3/3 | no |

## JPEG 50

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001231 | BCH_3 | <code>"8RYTTHDVKMU"</code> | ASCII5 | <code>"L&#92;&#92;UGITPJFZWMZ"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25003994 | BCH_3 | <code>"3LIZHJALSPW"</code> | ASCII6 | <code>"3LIXHBALQTW"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004939 | BCH_3 | <code>"5PCCWWBIRHE"</code> | ASCII7 | <code>";N5U&#92;u0007J&#92;tuLV"</code> | <code>0111</code> | 35 | 3/3 | no |
| 25005603 | BCH_3 | <code>"1DSBBDKVAXY"</code> | ASCII6 | <code>"I,SF@FM^1DY"</code> | <code>0111</code> | 18 | 3/3 | no |
| 25008803 | BCH_3 | <code>"1CWHQSWSDFJ"</code> | ASCII6 | <code>"0A^HUWV&#91;D@J"</code> | <code>0011</code> | 14 | 3/3 | no |

## JPEG 30

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25009846 | BCH_5 | <code>"5JBLMZGJH"</code> | ASCII6 | <code>"5&#42;F,M^OJX"</code> | <code>0001</code> | 8 | 5/5 | no |
| 25008122 | BCH_4 | <code>"3UAJENDMTP"</code> | ASCII6 | <code>"?TEJENDM7P"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25008406 | BCH_4 | <code>"5LIQKIQTXC"</code> | ASCII6 | <code>"UDIQOYCVIS"</code> | <code>0010</code> | 11 | 3/4 | yes |
| 25008955 | BCH_4 | <code>"0DAXOIWQIN"</code> | ASCII7 | <code>"s&#92;u0014}J&#96;&#92;u0010a&#92;u0002V&#92;u0007"</code> | <code>0011</code> | 35 | 3/3 | no |
| 25002042 | BCH_3 | <code>"0LGHAVZOMWA"</code> | ASCII6 | <code>"!LEHAD:OMWA"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25002482 | BCH_3 | <code>"2QSXHTHEMNJ"</code> | ASCII7 | <code>"eG&#92;u001f&#92;u0000&#92;u001a&#36;&#91;6u "</code> | <code>0011</code> | 6 | 3/3 | no |
| 25003852 | BCH_3 | <code>"4ILOPMEXCZF"</code> | ASCII6 | <code>"4ILMHMEYG&#91;&amp;"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25004516 | BCH_3 | <code>"0KXRPCMPANC"</code> | ASCII6 | <code>"0JXVPCMPQNG"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004958 | BCH_3 | <code>"4GSGXCTQYJN"</code> | ASCII6 | <code>"4VSGXBTQAJN"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25005626 | BCH_3 | <code>"6OBAEQKNFXM"</code> | ASCII6 | <code>"&amp;O&#42;AEY#OFXM"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25006106 | BCH_3 | <code>"7JBHGASYXZU"</code> | ASCII6 | <code>"7JX@GA#&#91;ZZW"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25006114 | BCH_3 | <code>"5LBFUNUBRAC"</code> | ASCII6 | <code>"5LCFULU#2AC"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006206 | BCH_3 | <code>"0QGODYYEKAI"</code> | ASCII6 | <code>"0QEODY8%KKI"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25006922 | BCH_3 | <code>"6QOXNWNOSGO"</code> | ASCII6 | <code>"^U=XNWFOWWK"</code> | <code>0111</code> | 8 | 3/3 | no |
| 25007650 | BCH_3 | <code>"5PBKGACELKX"</code> | ASCII6 | <code>"=R@AWIGETCH"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25007750 | BCH_3 | <code>"7MGIWERBLXM"</code> | ASCII6 | <code>"7/WIWDRBLX&#93;"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25008608 | BCH_3 | <code>"4SKGTEQWYRU"</code> | ASCII6 | <code>"=Q&#91;GTAUWYRE"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25009043 | BCH_3 | <code>"4VJRGSXFGRN"</code> | ASCII5 | <code>"&#91;LEYEG&#91;VGL&#92;&#92;VZE"</code> | <code>0011</code> | 27 | 3/3 | no |
| 25009922 | BCH_3 | <code>"5QAHNQKHJES"</code> | ASCII6 | <code>"5PALNY&#91;(KAS"</code> | <code>0011</code> | 6 | 3/3 | no |

## JPEG 20

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25004327 | BCH_SUPER | <code>"9TVUHX"</code> | ASCII7 | <code>"C&#92;u007fZ&#92;&#92;&#92;u0000:&#124;n&#92;u0000&#92;""</code> | <code>0111</code> | 39 | 3/3 | no |
| 25003192 | BCH_5 | <code>"6VAIGYREX"</code> | ASCII6 | <code>"6RAIO9ZMI"</code> | <code>0101</code> | 6 | 5/5 | no |
| 25000366 | BCH_4 | <code>"6UAFHUXGUY"</code> | ASCII6 | <code>"&gt;EAWHUH'EY"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25007003 | BCH_4 | <code>"3TKDKTQXJT"</code> | UInt64 | <code>"458945907197551638"</code> | <code>1110</code> | 48 | 4/4 | no |
| 25007138 | BCH_4 | <code>"3MRZMLVCKQ"</code> | ASCII6 | <code>"0HRJLNB9&#91;W"</code> | <code>0010</code> | 21 | 4/4 | no |
| 25010011 | BCH_4 | <code>"7SJLXSQMIF"</code> | ASCII7 | <code>"/Lq&#92;u0018m{&#93;b9&#92;f"</code> | <code>0011</code> | 34 | 3/3 | no |
| 25000691 | BCH_3 | <code>"9JIHOFVBTLG"</code> | ASCII5 | <code>"L&#91;UJSDSOTKHHWQ"</code> | <code>0011</code> | 23 | 3/3 | no |
| 25000694 | BCH_3 | <code>"3KJZTLNUKDM"</code> | ASCII5 | <code>"KZYK&#93;QVKUVUDF"</code> | <code>0011</code> | 11 | 3/3 | no |
| 25000886 | BCH_3 | <code>"1GGUNPOHDDT"</code> | ASCII6 | <code>"1GFU^SJHDDV"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25001229 | BCH_3 | <code>"1CDFPVKZKYZ"</code> | ASCII6 | <code>"9KDF06C;J1Z"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25001556 | BCH_3 | <code>"7YOWYXWIABE"</code> | ASCII6 | <code>"W&#91;&#95;WYX&#95;M!BE"</code> | <code>0011</code> | 6 | 2/3 | yes |
| 25001869 | BCH_3 | <code>"0VQHHMKFZDA"</code> | ASCII6 | <code>"2WQHHMKFXLA"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25001881 | BCH_3 | <code>"4TOQNYCSTTU"</code> | ASCII6 | <code>"4LOQJYC&#91;DTU"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25002006 | BCH_3 | <code>"4HPSFDLVQWV"</code> | ASCII6 | <code>"TMPVLDXWS34"</code> | <code>1011</code> | 20 | 3/3 | no |
| 25002047 | BCH_3 | <code>"9QIAQLFPAFE"</code> | ASCII7 | <code>"k&#92;u001fp&#92;u001d&#92;u001fs1&#92;u0010=d"</code> | <code>0011</code> | 34 | 3/3 | no |
| 25002482 | BCH_3 | <code>"2QSXHTHEMNJ"</code> | ASCII6 | <code>"4QWJ(UXMOLJ"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25003112 | BCH_3 | <code>"3NYOWDXNXTA"</code> | ASCII6 | <code>"1NYOW@&#92;&#92;O&#92;&#92;D!"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25003257 | BCH_3 | <code>"8AFLJWADQTQ"</code> | ASCII6 | <code>"8#F,JWADSTQ"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25003597 | BCH_3 | <code>"2BVGJWJOJDL"</code> | ASCII6 | <code>"2#VGOEJMZD."</code> | <code>0011</code> | 10 | 3/3 | no |
| 25004078 | BCH_3 | <code>"5CJORSXDDXK"</code> | ASCII6 | <code>"&#92;&#92;CJGRSXL@&#92;&#92;O"</code> | <code>0111</code> | 9 | 3/3 | no |
| 25004242 | BCH_3 | <code>"5SJLUWWSLHW"</code> | ASCII6 | <code>"UCLLUWWWMH&#95;"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25004515 | BCH_3 | <code>"4IIHOVDPNAL"</code> | ASCII6 | <code>"-IE@&#95;F&#36;QH(3"</code> | <code>1111</code> | 27 | 3/3 | no |
| 25004660 | BCH_3 | <code>"0FSTMHCDVBF"</code> | ASCII6 | <code>"0FSVDHC&#36;V&#92;"F"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25005505 | BCH_3 | <code>"0EQKKWKNWJM"</code> | ASCII6 | <code>"0EYK+WKN7JK"</code> | <code>0011</code> | 5 | 2/3 | yes |
| 25005964 | BCH_3 | <code>"7BNFEBZZFKV"</code> | ASCII5 | <code>"KYWZ&#93;AQNGJ&#93;O&#91;"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25006121 | BCH_3 | <code>"4DKGPFLVMKU"</code> | ASCII6 | <code>"5DKGPFNOMKE"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25006277 | BCH_3 | <code>"4CAOEXBPDLQ"</code> | ASCII6 | <code>"4C@N5XBP@&#92;&#92;S"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25006965 | BCH_3 | <code>"6JRVBWDDMHF"</code> | ASCII6 | <code>"6KRVBWEDO@W"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25007260 | BCH_3 | <code>"7CATZYBCZKG"</code> | ASCII6 | <code>"#CQ4ZYBIZ&#91;G"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25007261 | BCH_3 | <code>"5UWGZMEBWLG"</code> | ASCII6 | <code>"5UUEVEE WLG"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25007333 | BCH_3 | <code>"0HGJTIMJAVL"</code> | ASCII6 | <code>"1HGK&#92;&#92;HIMYVE"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25008050 | BCH_3 | <code>"9HAXYMNNCGF"</code> | ASCII6 | <code>"-JAXYHJNB7F"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25008062 | BCH_3 | <code>"7KVYFJNCEHI"</code> | ASCII7 | <code>"-/7&#92;u0010W/G&#92;u001fM8"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25008074 | BCH_3 | <code>"7SVAFZUKDWK"</code> | ASCII6 | <code>"7SVCDH5KDYK"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25008501 | BCH_3 | <code>"0KKRSDXGRHR"</code> | ASCII6 | <code>"4K&#91;2CDHGR(R"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25008621 | BCH_3 | <code>"0OIZDNRHBKR"</code> | ASCII6 | <code>"0OIJLNBAFSR"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25009456 | BCH_3 | <code>"7FRTNMFKGNA"</code> | ASCII5 | <code>"K&#93;VKINFY&#93;NNNP"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25010106 | BCH_3 | <code>"7UOUTKBSCHU"</code> | ASCII6 | <code>"7WMETKQ3CAQ"</code> | <code>0011</code> | 7 | 3/3 | no |

## JPEG 15

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25008118 | BCH_SUPER | <code>"8UOEGX"</code> | ASCII5 | <code>"RCSEHKFVJMK^^F"</code> | <code>1011</code> | 44 | 3/3 | no |
| 25004968 | BCH_5 | <code>"0BFANUYKX"</code> | ASCII6 | <code>"0FVAFQIKR"</code> | <code>0001</code> | 6 | 5/5 | no |
| 25005849 | BCH_5 | <code>"6IYHVSFVP"</code> | ASCII7 | <code>"e'&#92;u001dl&#92;u001f&#92;u0013u&#92;u0005K&#92;u0012"</code> | <code>0011</code> | 31 | 3/3 | no |
| 25006253 | BCH_5 | <code>"3CDVFGKXI"</code> | ASCII5 | <code>"MYZSMFCZ&#95;BVCYI"</code> | <code>0011</code> | 9 | 3/3 | no |
| 25007115 | BCH_5 | <code>"6EHCHINRX"</code> | ASCII5 | <code>"KZVXEZZEDUJONQ"</code> | <code>1111</code> | 46 | 3/3 | no |
| 25008231 | BCH_5 | <code>"6YVATYFLI"</code> | ASCII5 | <code>"BK^&#92;&#92;R&#95;&#93;A&#93;RRA&#92;&#92;C"</code> | <code>0011</code> | 26 | 3/3 | no |
| 25004145 | BCH_4 | <code>"1OMPPDMCDV"</code> | ASCII6 | <code>"1KMPT@MKEV"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25004705 | BCH_4 | <code>"4CLCFAFHRM"</code> | ASCII6 | <code>"&#36;3&#92;&#92;K^A&amp;H0M"</code> | <code>1010</code> | 9 | 4/4 | no |
| 25005888 | BCH_4 | <code>"7IKSNNAZNN"</code> | ASCII6 | <code>"7AK&#91;ONI8NN"</code> | <code>0010</code> | 10 | 4/4 | no |
| 25006656 | BCH_4 | <code>"1BSBMEFVEZ"</code> | ASCII6 | <code>"9CCBMUD^MZ"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25006940 | BCH_4 | <code>"7CLLABGPPU"</code> | ASCII6 | <code>"3CLLI&#92;"CRPE"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25007296 | BCH_4 | <code>"0SMAAGBCHB"</code> | ASCII6 | <code>"4VLQC&#92;"JCHB"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25007990 | BCH_4 | <code>"4DOJIHWCJX"</code> | ASCII7 | <code>"8oDntvrce"</code> | <code>0010</code> | 38 | 4/4 | no |
| 25000020 | BCH_3 | <code>"8VCAADKMLBZ"</code> | ASCII6 | <code>"9DCCCDKILPP"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25000744 | BCH_3 | <code>"8ITVRNOCCOA"</code> | ASCII6 | <code>"HI4VRJNGCCA"</code> | <code>0011</code> | 11 | 2/3 | yes |
| 25000855 | BCH_3 | <code>"9OBDOPETOKA"</code> | ASCII5 | <code>"X&#91;&#92;&#92;HKOYJOBKJP"</code> | <code>0011</code> | 20 | 3/3 | no |
| 25001066 | BCH_3 | <code>"2NQJNTLEYJR"</code> | ASCII6 | <code>"2NQNF&#36;DEYJC"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25001448 | BCH_3 | <code>"6SYVIZNRLGU"</code> | ASCII5 | <code>"KL&#93;OKI&#95;KWJYGZ"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25001793 | BCH_3 | <code>"4CEZWBCUVCC"</code> | ASCII6 | <code>"4CE:W@JWTCC"</code> | <code>1011</code> | 4 | 3/3 | no |
| 25002053 | BCH_3 | <code>"4EHDBCKTPCF"</code> | ASCII5 | <code>"HI&#91;BINQJ^RXH&#91;I"</code> | <code>0011</code> | 21 | 2/3 | yes |
| 25002106 | BCH_3 | <code>"8GMCFZJPQGK"</code> | ASCII6 | <code>"8!MCD^NXSAK"</code> | <code>0111</code> | 12 | 3/3 | no |
| 25003072 | BCH_3 | <code>"4KYHFNFKIZQ"</code> | ASCII6 | <code>"4KYHGNFKIZA"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25003224 | BCH_3 | <code>"2DJENBZFWNT"</code> | ASCII6 | <code>"2EJENBZFU.T"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25003272 | BCH_3 | <code>"1ZAHUFLBKSJ"</code> | ASCII6 | <code>"QZQH&#93;VNIKSJ"</code> | <code>0011</code> | 12 | 3/3 | no |
| 25003644 | BCH_3 | <code>"9NZEYIDYJBQ"</code> | ASCII5 | <code>"L&#91;WJIQ^&#93;E^WJX@"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25003988 | BCH_3 | <code>"6IRMHIJXWAU"</code> | ASCII6 | <code>"6I^EHIJXWQA"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25004073 | BCH_3 | <code>"8QHOZSVKLET"</code> | ASCII6 | <code>"8!H'ZSVKLET"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25004188 | BCH_3 | <code>"1XDSGLYQPAP"</code> | ASCII6 | <code>"5^DWGLIQXAT"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25004498 | BCH_3 | <code>"3NVBADBWEHZ"</code> | ASCII6 | <code>"S&gt;FH90FSDH&#91;"</code> | <code>0011</code> | 18 | 3/3 | no |
| 25004710 | BCH_3 | <code>"7IRIQKMAIQZ"</code> | ASCII7 | <code>"?7&#92;u0015&#92;u001c5}&#92;u0003'&#92;u000f("</code> | <code>0011</code> | 7 | 3/3 | no |
| 25005581 | BCH_3 | <code>"8PZKUZTVNWT"</code> | ASCII6 | <code>"8PX&#42;=:XR^G&#92;&#92;"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25005605 | BCH_3 | <code>"8DWOGLBYHBP"</code> | ASCII6 | <code>"8D&#91;GC,@&#95;XJP"</code> | <code>0011</code> | 10 | 3/3 | no |
| 25005884 | BCH_3 | <code>"2KBYNXJLBMD"</code> | ASCII6 | <code>"T&#91;B&#93;NXJLVMD"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25006277 | BCH_3 | <code>"4CAOEXBPDLQ"</code> | ASCII6 | <code>" C!OEX&#92;"PLMQ"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25007441 | BCH_3 | <code>"6HIWLUILNKV"</code> | ASCII6 | <code>"6(IWLUKL^;V"</code> | <code>0011</code> | 6 | 3/3 | no |
| 25008316 | BCH_3 | <code>"0JNJKCZLPHL"</code> | ASCII6 | <code>"8JNJKAZLXJG"</code> | <code>0011</code> | 4 | 3/3 | no |
| 25008520 | BCH_3 | <code>"9QMSNNOOUAH"</code> | ASCII6 | <code>"8Q&#92;&#92;SNJNOU!H"</code> | <code>0011</code> | 5 | 3/3 | no |
| 25009078 | BCH_3 | <code>"6SGZKLESEKX"</code> | ASCII7 | <code>"mJ;&#92;bv.'&#92;u0002&#95;P"</code> | <code>1011</code> | 19 | 3/3 | no |
| 25009904 | BCH_3 | <code>"4CPPPJGKNMN"</code> | ASCII6 | <code>"&lt;GXPPJGJME^"</code> | <code>0011</code> | 7 | 3/3 | no |

## JPEG 10

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25006291 | BCH_SUPER | <code>"6RJQVH"</code> | ASCII5 | <code>"XTUJHRX@MMCQTI"</code> | <code>0111</code> | 39 | 3/3 | no |
| 25000543 | BCH_5 | <code>"1PLUPPUQW"</code> | UInt64 | <code>"7586329151031580479"</code> | <code>1010</code> | 47 | 4/4 | no |
| 25008286 | BCH_5 | <code>"3KPAQRHLB"</code> | ASCII7 | <code>"h&#92;u0004RR{G&#92;u0011AL"</code> | <code>1110</code> | 54 | 4/4 | no |
| 25000023 | BCH_4 | <code>"5MGQULLHJM"</code> | ASCII7 | <code>"x&#92;u0010sW,&#36;&#92;f8a"</code> | <code>0010</code> | 39 | 4/4 | no |
| 25000750 | BCH_4 | <code>"0QLAPGVDVT"</code> | ASCII6 | <code>"T1,APFV VT"</code> | <code>1010</code> | 10 | 4/4 | no |
| 25001280 | BCH_4 | <code>"3KPRFAQDCJ"</code> | ASCII7 | <code>"//&#92;u0016)V9i&#92;u000eX"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25001412 | BCH_4 | <code>"3AYPMLQEPT"</code> | UInt64 | <code>"522054889611313447"</code> | <code>1010</code> | 38 | 4/4 | no |
| 25001804 | BCH_4 | <code>"8GYSDZAIDX"</code> | ASCII6 | <code>"8DX:%/@I@&#93;"</code> | <code>0010</code> | 16 | 4/4 | no |
| 25003431 | BCH_4 | <code>"3XGMPFCYJI"</code> | ASCII5 | <code>"YQDWY&#92;&#92;SM&#95;EDI"</code> | <code>1011</code> | 28 | 3/3 | no |
| 25003834 | BCH_4 | <code>"2FHMAIELFE"</code> | ASCII6 | <code>"6FL&#36;QIEBIW"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25005646 | BCH_4 | <code>"7BSECEMSSJ"</code> | UInt64 | <code>"9385445978986800818"</code> | <code>0110</code> | 44 | 4/4 | no |
| 25009698 | BCH_4 | <code>"2ASQICHMOD"</code> | ASCII6 | <code>"4B&#91;UIS(MMD"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25000798 | BCH_3 | <code>"9TWFWMQWMFN"</code> | ASCII6 | <code>"9PWFWMQ&#95;&#93;J."</code> | <code>1011</code> | 7 | 3/3 | no |
| 25000886 | BCH_3 | <code>"1GGUNPOHDDT"</code> | ASCII6 | <code>"1G&#36;&#36;ZZGJD@T"</code> | <code>1111</code> | 13 | 3/3 | no |
| 25001337 | BCH_3 | <code>"7EHUUTGOAGF"</code> | ASCII6 | <code>"7EH&#93;QTE&#95;IGB"</code> | <code>1011</code> | 7 | 3/3 | no |
| 25001718 | BCH_3 | <code>"3AXLWTUTADI"</code> | ASCII7 | <code>"&#92;u0011&#92;u001e6YrI)Hq"</code> | <code>1110</code> | 39 | 4/4 | no |
| 25003460 | BCH_3 | <code>"2LDAHBXFQCW"</code> | ASCII6 | <code>"6MD@J&amp;XBQBW"</code> | <code>0011</code> | 7 | 3/3 | no |
| 25003681 | BCH_3 | <code>"9SXDUJCCNNJ"</code> | ASCII6 | <code>"KCH0YBUCF,J"</code> | <code>0011</code> | 17 | 3/3 | no |
| 25003896 | BCH_3 | <code>"7ADELKXNRJW"</code> | ASCII6 | <code>"/GL,D&#92;&#92;4GP#W"</code> | <code>1111</code> | 32 | 3/3 | no |
| 25003956 | BCH_3 | <code>"0FXMLJRDUEQ"</code> | ASCII6 | <code>"0VXIJ&#92;&#92;R,&#92;&#92;1="</code> | <code>0011</code> | 21 | 3/3 | no |
| 25004269 | BCH_3 | <code>"7TPKNGHRKNS"</code> | ASCII5 | <code>"&#91;XQBLJI&#91;TES^YZ"</code> | <code>1011</code> | 37 | 3/3 | no |
| 25004480 | BCH_3 | <code>"6DWZUPFAVCP"</code> | ASCII6 | <code>"4L&#95;&#93;&#93;PLIX&#91;8"</code> | <code>1011</code> | 16 | 3/3 | no |
| 25005134 | BCH_3 | <code>"0PNFLSXJBXI"</code> | ASCII7 | <code>"XcW&gt;&#92;u00189&#92;t&#92;u0005&#93;)"</code> | <code>0011</code> | 44 | 3/3 | no |
| 25006012 | BCH_3 | <code>"7NKRSAHBZNE"</code> | ASCII6 | <code>"&amp;.&#91;QQMJJ&#91;OE"</code> | <code>0011</code> | 18 | 3/3 | no |
| 25006224 | BCH_3 | <code>"5WVZIFHLXRK"</code> | ASCII6 | <code>"UWFZOTQ(JZ)"</code> | <code>0011</code> | 22 | 3/3 | no |
| 25007041 | BCH_3 | <code>"9FETQQPZHSC"</code> | ASCII6 | <code>";FEHQKQZ YC"</code> | <code>0011</code> | 14 | 3/3 | no |
| 25007730 | BCH_3 | <code>"6WHHSUAZNDC"</code> | ASCII7 | <code>"&#92;r+ .i&#92;u0002&#92;u0007(m0"</code> | <code>1011</code> | 42 | 3/3 | no |
| 25008429 | BCH_3 | <code>"1WFVQKEEATX"</code> | ASCII6 | <code>"!W'6U.MEEWH"</code> | <code>0011</code> | 13 | 3/3 | no |
| 25009172 | BCH_3 | <code>"1ZXRPTHNVJL"</code> | ASCII6 | <code>"1KXPPVHN6HL"</code> | <code>0011</code> | 8 | 3/3 | no |
| 25009237 | BCH_3 | <code>"2UFKCLMTKEA"</code> | ASCII6 | <code>"2Q^KQ1OTK?C"</code> | <code>0011</code> | 21 | 3/3 | no |

## JPEG 5

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25001548 | BCH_SUPER | <code>"9BOJMC"</code> | ASCII7 | <code>"93uYXXO&#124;V~"</code> | <code>0111</code> | 45 | 3/3 | no |
| 25001997 | BCH_SUPER | <code>"9VSTPD"</code> | ASCII7 | <code>"&#42;&#92;u000f&#92;u0003onG&#92;u0017&#93;r"</code> | <code>1010</code> | 42 | 4/4 | no |
| 25003561 | BCH_SUPER | <code>"2RKZPB"</code> | ASCII5 | <code>"CNGSIRYK@RGJRC"</code> | <code>0111</code> | 36 | 3/3 | no |
| 25005532 | BCH_5 | <code>"2ZMOVBAIO"</code> | ASCII7 | <code>"W:M9h!Si-N"</code> | <code>1111</code> | 34 | 3/3 | no |
| 25002122 | BCH_4 | <code>"3HWQJGZYWO"</code> | ASCII7 | <code>"{&#92;u0006&#92;u007fHaU:&#92;u0002"</code> | <code>1101</code> | 45 | 5/5 | no |
| 25002236 | BCH_4 | <code>"5QRSGCBZOH"</code> | ASCII7 | <code>"&#92;u001bE&#92;u0017=Y~}ZZ&#92;u0004"</code> | <code>0011</code> | 29 | 3/3 | no |
| 25002451 | BCH_4 | <code>"5XGKLBRHHE"</code> | ASCII7 | <code>"e&#95;W&#92;u0010q+:B(&#92;u0014"</code> | <code>0011</code> | 46 | 3/3 | no |
| 25005563 | BCH_4 | <code>"5YMKYUXCVJ"</code> | ASCII7 | <code>"&#92;b&#92;u0019m&#124;&#92;t&#92;u0013G&#92;u0001&#92;u0006&#95;"</code> | <code>1111</code> | 49 | 3/3 | no |
| 25005700 | BCH_4 | <code>"7BJVFVSBOJ"</code> | ASCII5 | <code>"&#91;HEPBY^M&#93;HZZRS"</code> | <code>1111</code> | 41 | 3/3 | no |
| 25007899 | BCH_4 | <code>"9BXDROSLHB"</code> | ASCII7 | <code>"2&#92;u0017NgS&#92;u0012W&#92;bq&#92;u0014"</code> | <code>1011</code> | 38 | 3/3 | no |
| 25002061 | BCH_3 | <code>"3QEMSSXRKLP"</code> | ASCII7 | <code>"wV}&#92;b1:g2r "</code> | <code>0111</code> | 25 | 2/3 | no |
| 25006588 | BCH_3 | <code>"7GUMFBUKFKK"</code> | ASCII5 | <code>"E&#95;&#92;&#92;J&#91;^AD&#93;NWI&#93;"</code> | <code>0011</code> | 26 | 3/3 | no |
| 25007146 | BCH_3 | <code>"9DEXLPAJUFS"</code> | ASCII6 | <code>"%UQAK.!Z+%K"</code> | <code>0011</code> | 42 | 3/3 | no |
| 25008364 | BCH_3 | <code>"5HWNSTROYKF"</code> | ASCII7 | <code>")&#92;u001dS&#92;fNrKb&#92;u0004b"</code> | <code>0011</code> | 35 | 3/3 | no |
