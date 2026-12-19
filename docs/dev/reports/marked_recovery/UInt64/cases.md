# UInt64 wrong IDs

[Type report](README.md) | [Case data](wrong.csv)

Expected and recovered values are JSON strings. Errors compare the original 96 protected positions with the model decisions. Distance compares those decisions with the recovered codeword. A retained row passes both proposed checks. The version field contains all four raw bits.

## PNG

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000487 | BCH_4 | <code>"15984501193902276390"</code> | ASCII5 | <code>"KJYGFYJGKH&#95;VMU"</code> | <code>0111</code> | 23 | 3/3 | no |
| 25003259 | BCH_4 | <code>"10770871627757963501"</code> | UInt64 | <code>"13203176049692498415"</code> | <code>0110</code> | 13 | 4/4 | no |
| 25004195 | BCH_4 | <code>"3047910246347139386"</code> | ASCII7 | <code>"&#92;u0015&#92;u0013&#42;!&#92;u0002S&#92;u0016H&#92;u0015"</code> | <code>0010</code> | 16 | 4/4 | no |

## JPEG 75

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000355 | BCH_4 | <code>"18404873249147998494"</code> | UInt64 | <code>"18232030021263774136"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25002227 | BCH_4 | <code>"432461593741248237"</code> | ASCII6 | <code>"(&#95;#/@)G&#92;"QH"</code> | <code>1010</code> | 32 | 4/4 | no |
| 25003511 | BCH_4 | <code>"15164982937555135930"</code> | UInt64 | <code>"10555262727672392910"</code> | <code>0010</code> | 19 | 4/4 | no |
| 25003847 | BCH_4 | <code>"16967845925158862947"</code> | UInt64 | <code>"14445798978150793263"</code> | <code>0010</code> | 32 | 4/4 | no |
| 25004303 | BCH_4 | <code>"1452340153377257964"</code> | ASCII7 | <code>"~kwzwT Pc&#92;u0005"</code> | <code>0011</code> | 28 | 3/3 | no |
| 25005631 | BCH_4 | <code>"16706801614466812594"</code> | UInt64 | <code>"11122249548592285904"</code> | <code>0010</code> | 29 | 4/4 | no |
| 25006943 | BCH_4 | <code>"3579591671296842763"</code> | UInt64 | <code>"1886731157551340442"</code> | <code>1110</code> | 22 | 3/4 | no |
| 25007055 | BCH_4 | <code>"17551425790606725984"</code> | ASCII7 | <code>"{&#92;r.M0)pg.H"</code> | <code>1111</code> | 39 | 3/3 | no |
| 25008179 | BCH_4 | <code>"3959492964109467737"</code> | ASCII5 | <code>"DL&#93;HBSYL&#92;&#92;W@@SG"</code> | <code>0011</code> | 32 | 3/3 | no |
| 25009259 | BCH_4 | <code>"16244550362183980316"</code> | ASCII7 | <code>"yL&#92;u0007/a&#92;u0016G}.&#92;u0016"</code> | <code>0011</code> | 25 | 3/3 | no |
| 25010227 | BCH_4 | <code>"11162435079455241476"</code> | UInt64 | <code>"11126674563258770692"</code> | <code>0010</code> | 14 | 4/4 | no |

## JPEG 50

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25003575 | BCH_4 | <code>"18261013332666633881"</code> | UInt64 | <code>"18410486467480799513"</code> | <code>0010</code> | 22 | 4/4 | no |
| 25005375 | BCH_4 | <code>"2871588625757739506"</code> | UInt64 | <code>"12779525389681529328"</code> | <code>0010</code> | 20 | 4/4 | no |
| 25006683 | BCH_4 | <code>"11685326911548734050"</code> | UInt64 | <code>"16333375394282222407"</code> | <code>0010</code> | 21 | 4/4 | no |
| 25006947 | BCH_4 | <code>"4159126582000923635"</code> | UInt64 | <code>"4157226007466195923"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25007735 | BCH_4 | <code>"6868390876966421252"</code> | UInt64 | <code>"1004699904753885642"</code> | <code>0010</code> | 36 | 4/4 | no |
| 25008007 | BCH_4 | <code>"5381220731111777285"</code> | ASCII7 | <code>"%+{sr&#95;I&#92;u0004&#92;n"</code> | <code>0010</code> | 13 | 4/4 | no |
| 25008303 | BCH_4 | <code>"8204933094934099263"</code> | ASCII5 | <code>"BFNLBI&#95;ATBZ&#91;V@"</code> | <code>0011</code> | 22 | 3/3 | no |
| 25008886 | BCH_4 | <code>"16310305831754813061"</code> | ASCII7 | <code>"s&#92;u00173&#92;u000bwnvNJ"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25009099 | BCH_4 | <code>"7877090105953031854"</code> | UInt64 | <code>"7879500226320627388"</code> | <code>0010</code> | 13 | 4/4 | no |
| 25009311 | BCH_4 | <code>"16023446629523038308"</code> | UInt64 | <code>"14937497211590994952"</code> | <code>0110</code> | 25 | 4/4 | no |

## JPEG 30

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000987 | BCH_4 | <code>"883685160870939844"</code> | UInt64 | <code>"8792234804948648666"</code> | <code>1010</code> | 35 | 3/4 | no |
| 25001066 | BCH_4 | <code>"9158885309748131212"</code> | UInt64 | <code>"6853041201156990860"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25001574 | BCH_4 | <code>"13081804223292620975"</code> | UInt64 | <code>"1556493577390768315"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25002242 | BCH_4 | <code>"8999612225865350911"</code> | UInt64 | <code>"9070542820451250431"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25002351 | BCH_4 | <code>"17944349916861437094"</code> | UInt64 | <code>"8755564394887912888"</code> | <code>0010</code> | 23 | 4/4 | no |
| 25002980 | BCH_4 | <code>"16754651487861399802"</code> | UInt64 | <code>"16178190185517015258"</code> | <code>0110</code> | 7 | 4/4 | no |
| 25002990 | BCH_4 | <code>"6253187796535299674"</code> | UInt64 | <code>"6253187796870827102"</code> | <code>0010</code> | 7 | 3/4 | yes |
| 25003291 | BCH_4 | <code>"1208054308240934702"</code> | UInt64 | <code>"14476709888829223430"</code> | <code>1010</code> | 32 | 4/4 | no |
| 25003371 | BCH_4 | <code>"327343559612284493"</code> | UInt64 | <code>"15716812254881699985"</code> | <code>1110</code> | 45 | 4/4 | no |
| 25003552 | BCH_4 | <code>"17089068613483031876"</code> | UInt64 | <code>"17089070537628364238"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25004679 | BCH_4 | <code>"7376387186927080279"</code> | ASCII7 | <code>"+&#92;u0017f&#92;u0011&#92;u0007&#92;u001f&#92;u0014SX"</code> | <code>0010</code> | 18 | 4/4 | no |
| 25006975 | BCH_4 | <code>"15765860483184552563"</code> | ASCII7 | <code>"y&#92;u0016Ck#&#92;u0013#hY"</code> | <code>0010</code> | 29 | 4/4 | no |
| 25008430 | BCH_4 | <code>"16832010857690636940"</code> | UInt64 | <code>"16831661237689082508"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25009134 | BCH_4 | <code>"7211159655686132708"</code> | UInt64 | <code>"4905333139953998816"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25009323 | BCH_4 | <code>"1541530276022564377"</code> | ASCII7 | <code>"&#92;te&#92;u0013&#92;u001apCRt&#92;u0000"</code> | <code>0010</code> | 26 | 4/4 | no |
| 25009502 | BCH_4 | <code>"2480674482279535474"</code> | UInt64 | <code>"4210619964021142320"</code> | <code>0110</code> | 8 | 4/4 | no |
| 25009763 | BCH_4 | <code>"8689503899332264944"</code> | UInt64 | <code>"4098082979745784816"</code> | <code>1010</code> | 15 | 4/4 | no |
| 25009990 | BCH_4 | <code>"7966602254992502876"</code> | UInt64 | <code>"7678369128046358862"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25010230 | BCH_4 | <code>"11541158075450904635"</code> | UInt64 | <code>"16202346306384023603"</code> | <code>0010</code> | 7 | 4/4 | no |

## JPEG 20

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000048 | BCH_4 | <code>"4581477291377392145"</code> | UInt64 | <code>"13660795712807467537"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25000241 | BCH_4 | <code>"7267478701885565860"</code> | UInt64 | <code>"2871965189620313076"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25001182 | BCH_4 | <code>"15515294886207507758"</code> | UInt64 | <code>"15492543443713084782"</code> | <code>0110</code> | 18 | 4/4 | no |
| 25001478 | BCH_4 | <code>"7093459462758929972"</code> | UInt64 | <code>"5995282916985298582"</code> | <code>0110</code> | 23 | 4/4 | no |
| 25002538 | BCH_4 | <code>"363075314039692670"</code> | UInt64 | <code>"469613731390458174"</code> | <code>0010</code> | 14 | 4/4 | no |
| 25002865 | BCH_4 | <code>"8051527402213071584"</code> | UInt64 | <code>"9200508393511180896"</code> | <code>1010</code> | 7 | 4/4 | no |
| 25003024 | BCH_4 | <code>"5773942925164408910"</code> | UInt64 | <code>"5792089110450401359"</code> | <code>0010</code> | 10 | 4/4 | no |
| 25003106 | BCH_4 | <code>"14617575291241020272"</code> | UInt64 | <code>"14905821043374078816"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25003297 | BCH_4 | <code>"7800947003232487436"</code> | UInt64 | <code>"7008312919604734028"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25003974 | BCH_4 | <code>"16305659153317189201"</code> | UInt64 | <code>"7226327538284975729"</code> | <code>0010</code> | 14 | 4/4 | no |
| 25004023 | BCH_4 | <code>"17604680598803879955"</code> | ASCII7 | <code>"WYM&#92;u0003&#92;u000bHt(&#92;r"</code> | <code>0010</code> | 36 | 4/4 | no |
| 25004895 | BCH_4 | <code>"1016258258632849835"</code> | UInt64 | <code>"12564620206615083418"</code> | <code>0110</code> | 21 | 4/4 | no |
| 25005015 | BCH_4 | <code>"4123321198268175336"</code> | ASCII5 | <code>"GI^^WCQUQ&#92;&#92;ZH"</code> | <code>1010</code> | 32 | 4/4 | no |
| 25005366 | BCH_4 | <code>"3904585859362845837"</code> | UInt64 | <code>"4480343478912810121"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25005414 | BCH_4 | <code>"17844012479647551610"</code> | UInt64 | <code>"17846301662856581242"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25005430 | BCH_4 | <code>"15180469258451871411"</code> | UInt64 | <code>"15035720734364329635"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25005457 | BCH_4 | <code>"18406058619000242822"</code> | UInt64 | <code>"8065741098004169350"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25006108 | BCH_4 | <code>"9819139014065109285"</code> | UInt64 | <code>"4631062616373302053"</code> | <code>0010</code> | 12 | 4/4 | no |
| 25006153 | BCH_4 | <code>"6024649330375602688"</code> | UInt64 | <code>"7173065036331823620"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25006336 | BCH_4 | <code>"2244899155447331376"</code> | UInt64 | <code>"2280927264198310448"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25007085 | BCH_4 | <code>"15928301859254060256"</code> | UInt64 | <code>"15950679394729608384"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25007500 | BCH_4 | <code>"15353163836905282802"</code> | UInt64 | <code>"5841279815780195504"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25008475 | BCH_4 | <code>"12695582709066591223"</code> | ASCII6 | <code>",BV .&#91;2&#42;:&gt;"</code> | <code>1110</code> | 29 | 4/4 | no |
| 25008514 | BCH_4 | <code>"6097225367578421760"</code> | UInt64 | <code>"5779791962332932993"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25008534 | BCH_4 | <code>"3875945304136958934"</code> | UInt64 | <code>"8492170037777351642"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25008548 | BCH_4 | <code>"9737107058884839590"</code> | UInt64 | <code>"9737173029314070730"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25008567 | BCH_4 | <code>"8122345598732572609"</code> | ASCII7 | <code>"G&gt;&#92;u0019e4%&#92;u0011S&#92;u0018'"</code> | <code>0011</code> | 37 | 3/3 | no |
| 25008583 | BCH_4 | <code>"17524123532070160254"</code> | UInt64 | <code>"6355482874822192682"</code> | <code>0110</code> | 24 | 4/4 | no |
| 25008943 | BCH_4 | <code>"5238833007634306633"</code> | ASCII7 | <code>"do&#92;u0000li&#92;u000fHdLQ"</code> | <code>0111</code> | 21 | 3/3 | no |
| 25009502 | BCH_4 | <code>"2480674482279535474"</code> | UInt64 | <code>"11577382779580961136"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25009852 | BCH_4 | <code>"2668097095147543713"</code> | UInt64 | <code>"11927464942296718353"</code> | <code>0010</code> | 6 | 4/4 | no |

## JPEG 15

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000392 | BCH_4 | <code>"13636785608388077377"</code> | UInt64 | <code>"12482177452945793793"</code> | <code>0010</code> | 12 | 4/4 | no |
| 25000900 | BCH_4 | <code>"534748056590567344"</code> | UInt64 | <code>"2336180485767645104"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25000902 | BCH_4 | <code>"7934769598978618062"</code> | UInt64 | <code>"7375162186656873166"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25000940 | BCH_4 | <code>"7958296845536512282"</code> | UInt64 | <code>"9111218358732212504"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25001349 | BCH_4 | <code>"18227039826570082868"</code> | UInt64 | <code>"18222545297913673844"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25001949 | BCH_4 | <code>"17423962101846170560"</code> | UInt64 | <code>"16271076117178801029"</code> | <code>0010</code> | 10 | 4/4 | no |
| 25002240 | BCH_4 | <code>"5283159704642653111"</code> | UInt64 | <code>"5437398094664827892"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25002454 | BCH_4 | <code>"17043403990655454295"</code> | UInt64 | <code>"12543471576046824502"</code> | <code>0110</code> | 22 | 4/4 | no |
| 25002558 | BCH_4 | <code>"1325981482987848951"</code> | UInt64 | <code>"5937434406626637047"</code> | <code>0010</code> | 14 | 4/4 | no |
| 25003004 | BCH_4 | <code>"1782594354628317353"</code> | UInt64 | <code>"1782611946948546733"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25003028 | BCH_4 | <code>"2809366583305159657"</code> | UInt64 | <code>"3818463720389133297"</code> | <code>0110</code> | 12 | 4/4 | no |
| 25003056 | BCH_4 | <code>"6885133138601306941"</code> | UInt64 | <code>"6308532198605302589"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25003409 | BCH_4 | <code>"4363031533079089051"</code> | UInt64 | <code>"4367518640032042932"</code> | <code>0010</code> | 12 | 4/4 | no |
| 25003529 | BCH_4 | <code>"14670043919279255399"</code> | UInt64 | <code>"15831903083338589763"</code> | <code>0010</code> | 17 | 4/4 | no |
| 25003779 | BCH_4 | <code>"15049142510109286334"</code> | ASCII5 | <code>"CJOVP&#91;AQYTAMQV"</code> | <code>0011</code> | 39 | 3/3 | no |
| 25003904 | BCH_4 | <code>"3423551310773653078"</code> | UInt64 | <code>"4000012063066722166"</code> | <code>0010</code> | 7 | 3/4 | yes |
| 25004100 | BCH_4 | <code>"8277257746069668886"</code> | UInt64 | <code>"6331139773331489814"</code> | <code>0010</code> | 9 | 3/4 | yes |
| 25004157 | BCH_4 | <code>"13996606818277995157"</code> | UInt64 | <code>"14591080836293276565"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25004188 | BCH_4 | <code>"10968480201989190445"</code> | UInt64 | <code>"10968198725934084909"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25004229 | BCH_4 | <code>"17663697523758574764"</code> | UInt64 | <code>"17663134556625808520"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25004526 | BCH_4 | <code>"9209122044546683335"</code> | ASCII7 | <code>"U6&#92;u001b&#92;u001a8&#95;&#92;u001c&#92;u0010g"</code> | <code>0010</code> | 28 | 4/4 | no |
| 25004802 | BCH_4 | <code>"13891570837871731792"</code> | UInt64 | <code>"14238770234596075350"</code> | <code>0010</code> | 17 | 4/4 | no |
| 25004803 | BCH_4 | <code>"14983139321324942741"</code> | ASCII5 | <code>"YUGJWYUW&#95;GPIUA"</code> | <code>0111</code> | 37 | 3/3 | no |
| 25004812 | BCH_4 | <code>"16836923083318607160"</code> | UInt64 | <code>"16836923082915952700"</code> | <code>0010</code> | 6 | 4/4 | no |
| 25004850 | BCH_4 | <code>"17815955604703801690"</code> | UInt64 | <code>"17814808246074976351"</code> | <code>0110</code> | 17 | 4/4 | no |
| 25005244 | BCH_4 | <code>"4132881721440276813"</code> | UInt64 | <code>"13356104293031547725"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25005442 | BCH_4 | <code>"15486296728065669896"</code> | ASCII7 | <code>"cr&#92;u0005&#92;u0006&lt;NOo&#36;"</code> | <code>0010</code> | 23 | 4/4 | no |
| 25005480 | BCH_4 | <code>"4507663410661331868"</code> | UInt64 | <code>"4507943784649497496"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25005600 | BCH_4 | <code>"7943985885373742624"</code> | UInt64 | <code>"7797689472393113632"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25005761 | BCH_4 | <code>"6533645473126038634"</code> | UInt64 | <code>"6831162324754447722"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25005821 | BCH_4 | <code>"10195433528214467782"</code> | UInt64 | <code>"9654720079836147846"</code> | <code>1010</code> | 16 | 4/4 | no |
| 25005851 | BCH_4 | <code>"4261092120945516064"</code> | ASCII5 | <code>"EHRRE&#92;&#92;I&#92;&#92;UC&#92;&#92;B"</code> | <code>0010</code> | 27 | 3/4 | yes |
| 25006171 | BCH_4 | <code>"6595474377068238168"</code> | ASCII7 | <code>"}&#95;y23n=H#"</code> | <code>0110</code> | 47 | 4/4 | no |
| 25006449 | BCH_4 | <code>"16133832510435885017"</code> | UInt64 | <code>"14314347474627461073"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25006469 | BCH_4 | <code>"9576839974217521396"</code> | UInt64 | <code>"9576841067286173940"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25006605 | BCH_4 | <code>"1304157267396144621"</code> | UInt64 | <code>"3476026983520169452"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25006612 | BCH_4 | <code>"5341333304225686561"</code> | UInt64 | <code>"5631956767334327649"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25006750 | BCH_4 | <code>"5235063935980471961"</code> | UInt64 | <code>"13974221769787831949"</code> | <code>0010</code> | 33 | 4/4 | no |
| 25007224 | BCH_4 | <code>"14945746116740672694"</code> | UInt64 | <code>"10045697299696348850"</code> | <code>0010</code> | 10 | 4/4 | no |
| 25007404 | BCH_4 | <code>"12631495725266231358"</code> | UInt64 | <code>"12631473735301980350"</code> | <code>0010</code> | 5 | 4/4 | no |
| 25007924 | BCH_4 | <code>"5232803620906752098"</code> | UInt64 | <code>"2925131026550247522"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25007950 | BCH_4 | <code>"11887958963056797390"</code> | ASCII5 | <code>"AMNLVI&#91;BJUODJ&#92;&#92;"</code> | <code>0011</code> | 52 | 3/3 | no |
| 25007994 | BCH_4 | <code>"13859497341852874191"</code> | UInt64 | <code>"14434833301082238175"</code> | <code>0010</code> | 16 | 4/4 | no |
| 25008117 | BCH_4 | <code>"7222639600890345125"</code> | UInt64 | <code>"7215462264134709893"</code> | <code>0010</code> | 10 | 4/4 | no |
| 25008179 | BCH_4 | <code>"3959492964109467737"</code> | ASCII7 | <code>"&#92;u001do@&#92;u00159+K&#92;u0014JM"</code> | <code>0011</code> | 39 | 3/3 | no |
| 25008462 | BCH_4 | <code>"6714479929148584111"</code> | ASCII7 | <code>")&#92;u001bc}&#92;&#92;Y&#92;u00180O"</code> | <code>0010</code> | 20 | 4/4 | no |
| 25008774 | BCH_4 | <code>"7003020570350217616"</code> | UInt64 | <code>"2319136134505555088"</code> | <code>0010</code> | 15 | 4/4 | no |
| 25008886 | BCH_4 | <code>"16310305831754813061"</code> | UInt64 | <code>"15010700676663231149"</code> | <code>0110</code> | 17 | 4/4 | no |
| 25008988 | BCH_4 | <code>"13830249138606463996"</code> | ASCII7 | <code>"O{&#92;&#92;'&#92;u0016WT&#92;u007f~"</code> | <code>0010</code> | 11 | 4/4 | no |
| 25009257 | BCH_4 | <code>"17721747437136279151"</code> | UInt64 | <code>"13107844837610780271"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25009281 | BCH_4 | <code>"16289359891977073100"</code> | UInt64 | <code>"7137975079343616200"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25009556 | BCH_4 | <code>"6764635897218551795"</code> | ASCII7 | <code>".X&#92;u001e&#92;b&#92;u00116&#92;"OX"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25010109 | BCH_4 | <code>"2283450809713011714"</code> | UInt64 | <code>"2062774428106073218"</code> | <code>0010</code> | 9 | 4/4 | no |

## JPEG 10

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000020 | BCH_4 | <code>"16895354100783815150"</code> | UInt64 | <code>"13725312681763178958"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25000263 | BCH_4 | <code>"17543107391434979736"</code> | ASCII5 | <code>"OT&#91;K&#95;Z@MDRPMLD"</code> | <code>1111</code> | 45 | 3/3 | no |
| 25000404 | BCH_4 | <code>"13961406749198741831"</code> | UInt64 | <code>"13961424319908901059"</code> | <code>0010</code> | 8 | 4/4 | no |
| 25001784 | BCH_4 | <code>"10094816150714950489"</code> | UInt64 | <code>"10959296310527476511"</code> | <code>1010</code> | 12 | 4/4 | no |
| 25002525 | BCH_4 | <code>"9478190605030525964"</code> | UInt64 | <code>"7676765868006245388"</code> | <code>1110</code> | 21 | 4/4 | no |
| 25002538 | BCH_4 | <code>"363075314039692670"</code> | UInt64 | <code>"15175263070476612521"</code> | <code>0010</code> | 39 | 4/4 | no |
| 25002712 | BCH_4 | <code>"12406501901467367737"</code> | UInt64 | <code>"17018203171055384876"</code> | <code>0110</code> | 20 | 4/4 | no |
| 25002774 | BCH_4 | <code>"4316615624556226041"</code> | ASCII5 | <code>"SWOLFKRAKMZ&#93;WI"</code> | <code>0111</code> | 35 | 3/3 | no |
| 25002980 | BCH_4 | <code>"16754651487861399802"</code> | UInt64 | <code>"16916830844171117520"</code> | <code>0010</code> | 27 | 4/4 | no |
| 25003141 | BCH_4 | <code>"13871229288109818454"</code> | UInt64 | <code>"13891460458659340887"</code> | <code>0010</code> | 12 | 4/4 | no |
| 25004164 | BCH_4 | <code>"3623844179384308954"</code> | UInt64 | <code>"1319127068064191576"</code> | <code>0010</code> | 7 | 4/4 | no |
| 25004692 | BCH_4 | <code>"18090367839477900527"</code> | ASCII7 | <code>"oS,&#91;&#92;u0001&#92;u0002v&#92;u0011g"</code> | <code>0010</code> | 20 | 4/4 | no |
| 25005425 | BCH_4 | <code>"5142413887214455473"</code> | UInt64 | <code>"14364638337662230545"</code> | <code>0010</code> | 26 | 4/4 | no |
| 25005497 | BCH_4 | <code>"17912449001511808550"</code> | UInt64 | <code>"11609317381284395065"</code> | <code>0110</code> | 37 | 4/4 | no |
| 25005532 | BCH_4 | <code>"6427104271786360442"</code> | UInt64 | <code>"1761234337794677502"</code> | <code>0010</code> | 16 | 4/4 | no |
| 25006362 | BCH_4 | <code>"10993244794929653854"</code> | ASCII7 | <code>"M&#92;u0012k&#92;u001c)&#92;rs(-&#92;u0003"</code> | <code>0111</code> | 17 | 3/3 | no |
| 25006556 | BCH_4 | <code>"4280172449798810929"</code> | UInt64 | <code>"4062839427301355449"</code> | <code>0010</code> | 16 | 4/4 | no |
| 25006712 | BCH_4 | <code>"13459663037095852541"</code> | ASCII7 | <code>"&#92;&#92;7OgD+&#92;u001f+~"</code> | <code>0010</code> | 18 | 4/4 | no |
| 25007035 | BCH_4 | <code>"17501721311337793579"</code> | ASCII7 | <code>"Y&#92;u000fk&lt;5&#92;"&#92;u0019D-t"</code> | <code>0111</code> | 37 | 3/3 | no |
| 25007373 | BCH_4 | <code>"9653128504212845854"</code> | ASCII5 | <code>"QGRKZHQBYCX&#93;DD"</code> | <code>0011</code> | 30 | 3/3 | no |
| 25007723 | BCH_4 | <code>"18083123388456089418"</code> | ASCII5 | <code>"TS^UMRDNY@V"</code> | <code>0101</code> | 41 | 4/5 | no |
| 25009592 | BCH_4 | <code>"15184153877848109571"</code> | UInt64 | <code>"15150094305955258883"</code> | <code>0010</code> | 9 | 4/4 | no |
| 25009726 | BCH_4 | <code>"4646006514485342828"</code> | ASCII5 | <code>"@CXXTSYSHVQNXY"</code> | <code>0111</code> | 21 | 3/3 | no |

## JPEG 5

| Seed | Embedded ECC | Expected | Recovered type | Recovered ID | Version | Errors | Distance / limit | Retained |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 25000405 | BCH_4 | <code>"3566440752129852832"</code> | ASCII7 | <code>"BmFPs&#92;&#92;&#92;u0015hnO"</code> | <code>0111</code> | 52 | 3/3 | no |
| 25000792 | BCH_4 | <code>"11869235343050366279"</code> | ASCII7 | <code>"&#93;&#92;r&#92;u0004:0js&#92;u0018y&#36;"</code> | <code>0111</code> | 43 | 3/3 | no |
| 25001532 | BCH_4 | <code>"9883760115770455997"</code> | UInt64 | <code>"15725015527223657592"</code> | <code>0010</code> | 40 | 4/4 | no |
| 25001718 | BCH_4 | <code>"3010461914041312288"</code> | ASCII5 | <code>"HTWLAESDZOX@NL"</code> | <code>0011</code> | 48 | 3/3 | no |
| 25002465 | BCH_4 | <code>"646198247861676549"</code> | ASCII7 | <code>"N&#93;&#92;u001fxp{1V&#92;u001c"</code> | <code>1010</code> | 46 | 4/4 | no |
| 25002640 | BCH_4 | <code>"6024114981666791080"</code> | UInt64 | <code>"14858466617017982920"</code> | <code>0010</code> | 24 | 4/4 | no |
| 25005976 | BCH_4 | <code>"1328963436407252825"</code> | ASCII7 | <code>"&#92;u0001&#92;u001et&#91;'&#92;b=/N"</code> | <code>0010</code> | 35 | 4/4 | no |
| 25009934 | BCH_4 | <code>"8197805313983422472"</code> | ASCII7 | <code>"o&#92;u0015&#124;&#92;&#92;x-(xM"</code> | <code>1110</code> | 51 | 4/4 | no |
