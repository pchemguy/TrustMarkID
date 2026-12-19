# Incorrect IDs accepted by TrustMarkID

[Report](README.md) · [Full case data and cutoff decisions](evidence/wrong.csv) · [Interactive comparison](TrustMarkID-marked-recovery.html)

Each row represents one accepted file whose recovered ID differs from the embedded ID. A seed identifies the source across formats. The PNG column gives the outcome for the original marked PNG. Recovered IDs use JSON escaping so spaces and control characters remain visible.

The three scores are the mean absolute logit, 10th percentile of absolute logits and minimum absolute logit of the two scheme bits. Errors compare the 96 protected bits with the original codeword. Distance compares the same bits with the recovered codeword. Each denominator is the capacity of the corresponding scheme. Use the CSV for unrounded scores and every cutoff decision.

## Run 01

[All files](runs/run-01/) · 18 incorrect reads on 18 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24010410 | JPEG-30 | correct | BCH_5 ASCII7 | <code>x0768963</code> | BCH_3 ASCII7 | <code>"x 7f8&#92;u001bWsrV"</code> | 8/5 | 3/3 | 4.821752 | 1.545195 | 1.480154 |
| 24010542 | JPEG-30 | correct | BCH_4 UInt64 | <code>3150874766831107419</code> | BCH_4 ASCII7 | <code>"&#92;u0015nDz@&#42;K=&#92;r"</code> | 5/4 | 4/4 | 4.615814 | 1.572090 | 8.100462 |
| 24010634 | JPEG-20 | correct | BCH_4 ASCII7 | <code>x42702728</code> | BCH_4 UInt64 | <code>"17316485107061338737"</code> | 9/4 | 4/4 | 2.289524 | 0.630993 | 0.750553 |
| 24010658 | JPEG-10 | correct | BCH_4 ASCII5 | <code>RVFPHFUCBWAM</code> | BCH_4 UInt64 | <code>"15243633719921414169"</code> | 24/4 | 4/4 | 1.093626 | 0.188379 | 0.291558 |
| 24010770 | JPEG-20 | correct | BCH_3 ASCII5 | <code>TXUDLOFURAFMKS</code> | BCH_3 ASCII5 | <code>"DX&#93;@LOBURKFMKW"</code> | 6/3 | 3/3 | 3.407576 | 1.041599 | 2.640633 |
| 24010786 | JPEG-20 | correct | BCH_3 ASCII5 | <code>DWHDUBPXCRPWCU</code> | BCH_3 ASCII5 | <code>"EWHDTFTXARQWC&#93;"</code> | 7/3 | 3/3 | 2.927770 | 0.630402 | 2.774356 |
| 24010787 | JPEG-50 | not-detected | BCH_3 ASCII5 | <code>VBSPMADBVXDTDO</code> | BCH_3 ASCII5 | <code>"ZB@TM@EBRXDUAE"</code> | 16/3 | 3/3 | 1.806979 | 0.302985 | 0.334727 |
| 24010796 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x106156994</code> | BCH_3 ASCII5 | <code>"WGBXNKRZKITV@P"</code> | 25/3 | 3/3 | 2.084643 | 0.444852 | 2.461737 |
| 24010828 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x928476159</code> | BCH_3 ASCII7 | <code>"xy2r47ta&#92;u0011Y"</code> | 10/3 | 3/3 | 5.149196 | 1.406016 | 5.220401 |
| 24010848 | JPEG-20 | correct | BCH_3 ASCII5 | <code>YOEJWLPIBRPAID</code> | BCH_3 ASCII5 | <code>"YMEJVL@IBVPAKT"</code> | 5/3 | 3/3 | 6.339130 | 2.244266 | 10.091686 |
| 24010876 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x560495636</code> | BCH_3 ASCII7 | <code>"y5$2d-P6b6"</code> | 18/3 | 3/3 | 3.202074 | 0.594237 | 0.649859 |
| 24010878 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x712319717</code> | BCH_3 ASCII7 | <code>"xe12309&#92;u00171?"</code> | 9/3 | 3/3 | 4.855515 | 1.430093 | 0.896590 |
| 24010902 | JPEG-30 | correct | BCH_3 ASCII6 | <code>A2155434800</code> | BCH_3 ASCII6 | <code>"A21544348R"</code> | 4/3 | 3/3 | 4.751260 | 1.439460 | 3.694166 |
| 24010956 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x552450845</code> | BCH_3 ASCII7 | <code>"t%5345 ,&#92;u0015="</code> | 8/3 | 3/3 | 5.964417 | 1.056026 | 8.007019 |
| 24010977 | JPEG-10 | correct | BCH_3 ASCII5 | <code>CTLMEELNTAJUGZ</code> | BCH_3 ASCII5 | <code>"MD&#91;JD&#93;PJVIKWG&#92;&#92;"</code> | 23/3 | 3/3 | 0.840821 | 0.145807 | 0.979777 |
| 24010979 | PNG | wrong-id | BCH_3 ASCII5 | <code>KJTYQTWLYINMIK</code> | BCH_3 ASCII5 | <code>"GCTYRDGUK@ZMIK"</code> | 21/3 | 3/3 | 1.172018 | 0.262382 | 0.100329 |
| 24010996 | JPEG-30 | correct | BCH_3 ASCII6 | <code>A6780221230</code> | BCH_3 ASCII6 | <code>"I&amp;7&lt;P2Z1030"</code> | 5/3 | 3/3 | 6.781110 | 2.211714 | 2.530566 |
| 24011004 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x628118814</code> | BCH_3 ASCII5 | <code>"&#92;&#92;CV&#95;R@YJK&#92;&#92;OVAU"</code> | 20/3 | 3/3 | 2.196712 | 0.228252 | 5.229955 |

## Run 02

[All files](runs/run-02/) · 13 incorrect reads on 13 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24020362 | JPEG-20 | correct | BCH_5 ASCII7 | <code>x9192206</code> | BCH_3 ASCII7 | <code>"X11(2&#92;u0016t$T&#92;u0000"</code> | 17/5 | 3/3 | 1.915110 | 0.268145 | 1.184010 |
| 24020572 | JPEG-30 | correct | BCH_4 UInt64 | <code>2090644675134126690</code> | BCH_4 UInt64 | <code>"2091770605105609378"</code> | 5/4 | 4/4 | 6.091559 | 2.295749 | 2.886823 |
| 24020675 | JPEG-75 | not-detected | BCH_4 ASCII5 | <code>YQUCCWSLQSGS</code> | BCH_4 UInt64 | <code>"4631551016285033628"</code> | 27/4 | 4/4 | 0.590102 | 0.090730 | 0.470977 |
| 24020835 | PNG | wrong-id | BCH_3 ASCII5 | <code>RJQSNSTXYGGCAY</code> | BCH_3 ASCII5 | <code>"RJIS^SVPYILKQK"</code> | 15/3 | 3/3 | 2.117140 | 0.347652 | 1.273464 |
| 24020841 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x150867062</code> | BCH_3 ASCII7 | <code>"z&#92;"&#92;u0014603v222"</code> | 17/3 | 3/3 | 1.734333 | 0.275941 | 0.569616 |
| 24020891 | JPEG-75 | not-detected | BCH_3 ASCII7 | <code>x950056653</code> | BCH_3 ASCII7 | <code>"Z!&#92;u000700542w&#92;u0001"</code> | 15/3 | 3/3 | 2.038901 | 0.327849 | 3.108385 |
| 24020926 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x598938064</code> | BCH_3 ASCII7 | <code>"xu)p97&lt;0~0"</code> | 9/3 | 3/3 | 4.687145 | 0.927094 | 4.330919 |
| 24020950 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A5284714109</code> | BCH_3 ASCII6 | <code>"A43&#92;&#92;47141Q!"</code> | 7/3 | 3/3 | 2.016840 | 0.441300 | 2.060994 |
| 24020960 | JPEG-20 | correct | BCH_3 ASCII5 | <code>EKCGHNBFVMERTB</code> | BCH_3 ASCII5 | <code>"UKCOHNBFTMEVPB"</code> | 5/3 | 3/3 | 5.486415 | 1.112975 | 7.021068 |
| 24020985 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x218131523</code> | BCH_3 ASCII7 | <code>"x01&#124;QW35r#"</code> | 11/3 | 3/3 | 2.519353 | 0.344497 | 1.316208 |
| 24020992 | JPEG-10 | correct | BCH_3 ASCII5 | <code>GALATXVZIQZVSJ</code> | BCH_3 ASCII5 | <code>"A@OQ^XVZJUR@YJ"</code> | 24/3 | 3/3 | 2.216866 | 0.532471 | 0.553333 |
| 24020997 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A8792668365</code> | BCH_3 ASCII6 | <code>"A2W126&gt;8#6T"</code> | 5/3 | 3/3 | 6.513849 | 2.040003 | 7.576092 |
| 24021019 | JPEG-30 | not-detected | BCH_3 ASCII7 | <code>x140459319</code> | BCH_3 ASCII7 | <code>"&#92;&#92;q&#92;u0014375ys1/"</code> | 22/3 | 3/3 | 0.644477 | 0.147034 | 0.874207 |

## Run 03

[All files](runs/run-03/) · 18 incorrect reads on 18 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24030693 | JPEG-5 | correct | BCH_4 ASCII6 | <code>A711176406</code> | BCH_3 ASCII5 | <code>"RMHSS&#91;DOG@K^&#91;H"</code> | 47/4 | 3/3 | 0.088093 | 0.012161 | 0.003957 |
| 24030770 | JPEG-30 | correct | BCH_3 ASCII5 | <code>CYVKGNXPQHIFDR</code> | BCH_3 ASCII5 | <code>"CYVKG&#95;PPQHIBDV"</code> | 5/3 | 3/3 | 4.878766 | 1.734328 | 2.608056 |
| 24030782 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x288554027</code> | BCH_3 ASCII7 | <code>"zB8(=&#92;u0014d&#92;u0012&#92;u00123"</code> | 16/3 | 3/3 | 2.926842 | 0.590946 | 4.321430 |
| 24030783 | JPEG-5 | not-detected | BCH_3 ASCII7 | <code>x209751071</code> | BCH_3 ASCII7 | <code>"GXkhyv9&#92;u0017@&#92;u0011"</code> | 45/3 | 3/3 | 0.249561 | 0.026719 | 0.036599 |
| 24030810 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x006125511</code> | BCH_3 ASCII7 | <code>"&#96;2}2(45!&#92;r&#92;t"</code> | 22/3 | 3/3 | 0.877370 | 0.232832 | 0.835573 |
| 24030866 | JPEG-20 | correct | BCH_3 ASCII5 | <code>ETWUOIMEIXBSHZ</code> | BCH_3 ASCII5 | <code>"ETWUMAMDY&#93;BSH&#93;"</code> | 13/3 | 3/3 | 3.946665 | 0.726799 | 0.093834 |
| 24030874 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x364838817</code> | BCH_3 ASCII7 | <code>"h32$&#92;b#&#92;u001001&#92;u000b"</code> | 12/3 | 3/3 | 2.795842 | 0.472336 | 4.478122 |
| 24030881 | JPEG-10 | correct | BCH_3 ASCII5 | <code>YOXZRXRAETOFTN</code> | BCH_3 ASCII5 | <code>"UWZKRX&#91;A&#93;&#92;&#92;IGPO"</code> | 21/3 | 3/3 | 1.369014 | 0.198354 | 0.502442 |
| 24030909 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x667357182</code> | BCH_3 ASCII7 | <code>"x&#92;u00162767718&#92;""</code> | 5/3 | 3/3 | 5.169578 | 1.581484 | 6.468566 |
| 24030915 | JPEG-75 | not-detected | BCH_3 ASCII5 | <code>QRFAEHSDUMJXSK</code> | BCH_3 ASCII5 | <code>"QRBIU@PEQIJXRB"</code> | 14/3 | 3/3 | 1.123948 | 0.128242 | 0.199514 |
| 24030928 | JPEG-10 | correct | BCH_3 ASCII5 | <code>DJJYTDJAMGOPOX</code> | BCH_3 ASCII7 | <code>"m&#92;u0005W/&#92;u0002/r&#92;u001b&#92;u0003x"</code> | 24/3 | 3/3 | 1.964106 | 0.387641 | 1.107487 |
| 24030943 | PNG | wrong-id | BCH_3 ASCII7 | <code>x961816536</code> | BCH_3 ASCII7 | <code>"&#96;i6P82'&#92;u0014s6"</code> | 15/3 | 3/3 | 2.445526 | 0.606657 | 1.040111 |
| 24030951 | PNG | wrong-id | BCH_3 ASCII6 | <code>A4023380785</code> | BCH_3 ASCII5 | <code>"TTCAFC&#91;DKFRYZ"</code> | 22/3 | 3/3 | 1.157310 | 0.122792 | 2.255549 |
| 24030973 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x983842911</code> | BCH_3 ASCII7 | <code>"&#92;u007f&#92;u0019(p862&#92;t&#92;u0013)"</code> | 19/3 | 3/3 | 4.228954 | 0.893201 | 3.111845 |
| 24030978 | JPEG-20 | correct | BCH_3 ASCII5 | <code>VMNIRRGUFBHBRN</code> | BCH_3 ASCII5 | <code>"VMNIFRFTFBJPRN"</code> | 6/3 | 3/3 | 4.275222 | 0.928232 | 2.385303 |
| 24030987 | JPEG-30 | not-detected | BCH_3 ASCII7 | <code>x942485331</code> | BCH_3 ASCII5 | <code>"XBW^I&#91;TBSSXPIC"</code> | 34/3 | 3/3 | 0.455256 | 0.049144 | 0.432078 |
| 24030994 | JPEG-30 | correct | BCH_3 ASCII5 | <code>TLCGMISEYKVSXK</code> | BCH_3 ASCII5 | <code>"T&#92;&#92;CGLIWG&#93;&#91;VSXK"</code> | 4/3 | 3/3 | 5.876282 | 2.350335 | 9.624343 |
| 24030995 | JPEG-50 | not-detected | BCH_3 ASCII5 | <code>RZGTYTWOAIYGNE</code> | BCH_3 ASCII5 | <code>"RBMT&#95;PZOPJXOHA"</code> | 20/3 | 3/3 | 1.201323 | 0.211865 | 0.359902 |

## Run 04

[All files](runs/run-04/) · 20 incorrect reads on 20 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24040079 | JPEG-20 | not-detected | BCH_SUPER UInt36 | <code>5458449417</code> | BCH_4 UInt64 | <code>"10264743755951588973"</code> | 44/8 | 4/4 | 0.641429 | 0.074097 | 0.345466 |
| 24040371 | JPEG-5 | not-detected | BCH_5 ASCII5 | <code>XYDBOLAPO</code> | BCH_3 ASCII7 | <code>"&#92;u000fm&#92;&#92;^w-&#92;u0005K&#95;V"</code> | 57/5 | 3/3 | 0.073302 | 0.010054 | 0.003261 |
| 24040419 | JPEG-10 | not-detected | BCH_5 ASCII5 | <code>LRXSMKWDQ</code> | BCH_3 ASCII5 | <code>"RJ&#93;YMBAFYKIOBG"</code> | 42/5 | 3/3 | 0.269655 | 0.048722 | 0.224934 |
| 24040519 | JPEG-75 | not-detected | BCH_4 ASCII6 | <code>A820545688</code> | BCH_4 ASCII6 | <code>"IPR91$,3:1"</code> | 20/4 | 4/4 | 1.649209 | 0.322583 | 0.374950 |
| 24040536 | JPEG-10 | correct | BCH_4 ASCII7 | <code>x75004206</code> | BCH_4 UInt64 | <code>"15191115630722625709"</code> | 10/4 | 4/4 | 4.056047 | 0.969690 | 1.047300 |
| 24040587 | JPEG-30 | not-detected | BCH_4 ASCII7 | <code>x81795348</code> | BCH_4 ASCII7 | <code>"y9!&#92;u00129}{&lt;?"</code> | 17/4 | 4/4 | 0.547317 | 0.076230 | 0.968382 |
| 24040766 | JPEG-30 | correct | BCH_4 UInt64 | <code>18029314236827851062</code> | BCH_4 UInt64 | <code>"8887006993265875222"</code> | 6/4 | 4/4 | 5.455110 | 1.220114 | 5.744883 |
| 24040769 | JPEG-10 | correct | BCH_3 ASCII5 | <code>WMLLNWNEAQKDUI</code> | BCH_3 ASCII5 | <code>"VYLTLADESQOV&#93;I"</code> | 21/3 | 3/3 | 1.172787 | 0.247853 | 0.671152 |
| 24040809 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x899399962</code> | BCH_3 ASCII7 | <code>"h81}19(962"</code> | 5/3 | 3/3 | 3.664899 | 0.654500 | 5.011253 |
| 24040816 | JPEG-10 | correct | BCH_3 ASCII5 | <code>RYZSVGAVBREBUQ</code> | BCH_3 ASCII5 | <code>"Z&#91;YRVKIVFPMC&#93;E"</code> | 14/3 | 3/3 | 2.622075 | 0.470841 | 0.739667 |
| 24040820 | JPEG-5 | correct | BCH_3 ASCII6 | <code>A9229428964</code> | BCH_3 ASCII6 | <code>"TZ7+9F68Q05"</code> | 25/3 | 3/3 | 1.277917 | 0.261512 | 0.941043 |
| 24040827 | JPEG-50 | not-detected | BCH_3 ASCII7 | <code>x969045663</code> | BCH_3 ASCII7 | <code>"=&#92;u0019&#92;u00059a t6fB"</code> | 23/3 | 3/3 | 1.270123 | 0.210606 | 0.513257 |
| 24040907 | JPEG-50 | not-detected | BCH_3 ASCII7 | <code>x677818234</code> | BCH_3 ASCII7 | <code>"c6&#92;u000f&#92;u0017&#92;u001c&#92;u001382&#92;u001a4"</code> | 15/3 | 3/3 | 1.375636 | 0.335888 | 0.234840 |
| 24040927 | JPEG-75 | not-detected | BCH_3 ASCII7 | <code>x759765298</code> | BCH_3 ASCII7 | <code>"X7u9&#92;u0017w4 &#92;ny"</code> | 17/3 | 3/3 | 1.599125 | 0.273908 | 0.790049 |
| 24040968 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x680763276</code> | BCH_3 ASCII7 | <code>"x&#92;u0016827&amp;3235"</code> | 4/3 | 3/3 | 5.187191 | 1.146773 | 5.351732 |
| 24041002 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x497593116</code> | BCH_3 ASCII6 | <code>"&#92;&#92;MW@=J;9D:+"</code> | 18/3 | 3/3 | 0.723307 | 0.145538 | 0.630787 |
| 24041010 | JPEG-30 | correct | BCH_3 ASCII5 | <code>FQTPTOCBRGPOUV</code> | BCH_3 ASCII5 | <code>"DQ&#92;&#92;PDOCBRGPOUT"</code> | 6/3 | 3/3 | 6.279550 | 1.580403 | 3.870095 |
| 24041015 | JPEG-50 | not-detected | BCH_3 ASCII6 | <code>A4787315298</code> | BCH_3 ASCII6 | <code>"I$7)W#1X&#92;"99"</code> | 18/3 | 3/3 | 1.934815 | 0.356254 | 0.621693 |
| 24041020 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x439358697</code> | BCH_3 ASCII7 | <code>"x%&#92;u0001);5(n9?"</code> | 12/3 | 3/3 | 3.138662 | 0.793514 | 3.146962 |
| 24041022 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x311254348</code> | BCH_3 ASCII7 | <code>".51q2u&#92;u0001!4:"</code> | 17/3 | 3/3 | 1.705143 | 0.239338 | 0.906950 |

## Run 05

[All files](runs/run-05/) · 12 incorrect reads on 12 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24050513 | JPEG-10 | correct | BCH_4 ASCII5 | <code>YMLFRASETPAO</code> | BCH_4 ASCII7 | <code>"w^9&#92;u0000&#92;u00110HVm"</code> | 27/4 | 4/4 | 1.039622 | 0.230841 | 1.019472 |
| 24050581 | JPEG-20 | correct | BCH_4 ASCII6 | <code>A603328966</code> | BCH_4 ASCII6 | <code>"@72Q328866"</code> | 5/4 | 4/4 | 5.316467 | 1.184453 | 0.955661 |
| 24050625 | JPEG-5 | correct | BCH_4 ASCII5 | <code>CRZSESOIYAGE</code> | BCH_4 UInt64 | <code>"11544173784209672951"</code> | 37/4 | 4/4 | 0.098350 | 0.010556 | 0.049567 |
| 24050780 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x532672373</code> | BCH_3 ASCII7 | <code>"x1S2v72971"</code> | 4/3 | 3/3 | 6.047181 | 2.024060 | 3.233403 |
| 24050804 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A4143141429</code> | BCH_3 ASCII6 | <code>"I49479N1$29"</code> | 8/3 | 3/3 | 6.523988 | 2.302576 | 5.856116 |
| 24050811 | JPEG-50 | not-detected | BCH_3 ASCII7 | <code>x753212014</code> | BCH_3 ASCII7 | <code>"8?u3&#92;u001632&#92;"!="</code> | 10/3 | 3/3 | 1.504511 | 0.388213 | 0.862148 |
| 24050823 | JPEG-30 | not-detected | BCH_3 ASCII6 | <code>A3034365149</code> | BCH_3 ASCII5 | <code>"JHPOGUZ@FTKDLU"</code> | 42/3 | 3/3 | 0.205580 | 0.031999 | 0.133105 |
| 24050830 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x477765219</code> | BCH_3 ASCII7 | <code>"&#92;b65&#92;u0000?473g&#92;&#92;"</code> | 24/3 | 3/3 | 0.775212 | 0.178160 | 0.336030 |
| 24050859 | JPEG-50 | not-detected | BCH_3 ASCII7 | <code>x916782958</code> | BCH_3 ASCII7 | <code>"H2=&amp;10p&#92;u0018&#92;u0017="</code> | 23/3 | 3/3 | 1.087414 | 0.184097 | 0.013097 |
| 24050869 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A3768297825</code> | BCH_3 ASCII6 | <code>"A5?69297821"</code> | 4/3 | 3/3 | 7.728620 | 1.673139 | 7.740169 |
| 24050906 | JPEG-50 | correct | BCH_3 ASCII7 | <code>x819127246</code> | BCH_3 ASCII7 | <code>"h:150&#92;u00127206"</code> | 5/3 | 3/3 | 7.363179 | 2.810023 | 0.180078 |
| 24050994 | JPEG-30 | correct | BCH_3 ASCII5 | <code>RKVVLENRMLROXH</code> | BCH_3 ASCII5 | <code>"RKFVLENBMNROYH"</code> | 4/3 | 3/3 | 5.437475 | 1.986130 | 4.339465 |

## Run 06

[All files](runs/run-06/) · 15 incorrect reads on 15 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24060635 | JPEG-30 | not-detected | BCH_4 ASCII7 | <code>x22307132</code> | BCH_4 ASCII7 | <code>"h2&#92;u0014h9&#92;u0013132"</code> | 16/4 | 4/4 | 2.361400 | 0.376940 | 3.776421 |
| 24060748 | JPEG-20 | correct | BCH_4 UInt64 | <code>11542565204277436586</code> | BCH_4 UInt64 | <code>"11684701340142772394"</code> | 6/4 | 4/4 | 5.162230 | 1.644541 | 6.143069 |
| 24060777 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x649297108</code> | BCH_3 ASCII7 | <code>"i6493y71&lt;&#92;u0018"</code> | 5/3 | 3/3 | 6.466414 | 1.466441 | 7.117364 |
| 24060779 | JPEG-75 | not-detected | BCH_3 ASCII7 | <code>x672830330</code> | BCH_3 ASCII7 | <code>"rbG281 7&#92;u00131"</code> | 15/3 | 3/3 | 1.417165 | 0.120946 | 0.493826 |
| 24060788 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A7323272690</code> | BCH_3 ASCII6 | <code>"!W322672690"</code> | 5/3 | 2/3 | 5.152389 | 1.252765 | 1.253393 |
| 24060792 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x036797072</code> | BCH_3 ASCII7 | <code>"Hu&#92;u00136794072"</code> | 5/3 | 3/3 | 3.926662 | 1.007233 | 2.354284 |
| 24060819 | JPEG-50 | correct | BCH_3 ASCII5 | <code>FYPPOKTXEJRAVZ</code> | BCH_3 ASCII5 | <code>"FXPPMK&#92;&#92;XD^R@WZ"</code> | 6/3 | 3/3 | 2.233549 | 0.651753 | 3.017313 |
| 24060833 | JPEG-20 | correct | BCH_3 ASCII5 | <code>CZDYRIPOMSXOUO</code> | BCH_3 ASCII5 | <code>"CRDYZ&#91;POM&#91;XOUO"</code> | 4/3 | 3/3 | 7.580504 | 3.125113 | 11.182497 |
| 24060908 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x439483724</code> | BCH_3 ASCII7 | <code>"h03;0z67r4"</code> | 9/3 | 3/3 | 5.072650 | 0.772370 | 6.826374 |
| 24060930 | JPEG-20 | correct | BCH_3 ASCII5 | <code>YEYJGFHCYPZDXM</code> | BCH_3 ASCII5 | <code>"YGAIGVLCYDZQX&#93;"</code> | 19/3 | 3/3 | 0.995571 | 0.173225 | 0.883749 |
| 24060937 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x400873320</code> | BCH_3 ASCII7 | <code>"Z400:77920"</code> | 6/3 | 3/3 | 5.189577 | 0.749089 | 0.789202 |
| 24060955 | JPEG-75 | not-detected | BCH_3 ASCII7 | <code>x706813139</code> | BCH_3 ASCII7 | <code>"H5 3p1b5&#92;u0007&#92;u001d"</code> | 21/3 | 3/3 | 1.131749 | 0.155544 | 0.946920 |
| 24060960 | JPEG-30 | correct | BCH_3 ASCII5 | <code>DNZPQUORWYCPZJ</code> | BCH_3 ASCII5 | <code>"DNXPAUOZWYC@^J"</code> | 6/3 | 3/3 | 8.225244 | 3.295046 | 10.685230 |
| 24060982 | JPEG-10 | correct | BCH_3 ASCII6 | <code>A3028141045</code> | BCH_3 ASCII6 | <code>"JS36810I $5"</code> | 18/3 | 3/3 | 1.775002 | 0.300504 | 2.771817 |
| 24060998 | JPEG-30 | correct | BCH_3 ASCII6 | <code>A0361247127</code> | BCH_3 ASCII6 | <code>"A8;6106W527"</code> | 4/3 | 3/3 | 6.254753 | 2.605365 | 4.438004 |

## Run 07

[All files](runs/run-07/) · 21 incorrect reads on 21 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24070094 | JPEG-10 | correct | BCH_SUPER UInt36 | <code>30694956094</code> | BCH_3 ASCII5 | <code>"ZYZBIQZF@IVICY"</code> | 46/8 | 3/3 | 0.079177 | 0.013258 | 0.017584 |
| 24070306 | JPEG-20 | correct | BCH_5 ASCII5 | <code>QSDFVMRBK</code> | BCH_3 ASCII5 | <code>"QRNFDNBBKT@CF^"</code> | 10/5 | 3/3 | 3.388324 | 0.512996 | 0.521880 |
| 24070360 | JPEG-20 | correct | BCH_5 ASCII7 | <code>x5809172</code> | BCH_3 ASCII7 | <code>"x58P=072T9"</code> | 4/5 | 3/3 | 6.078565 | 1.428583 | 1.457120 |
| 24070423 | JPEG-10 | not-detected | BCH_5 ASCII6 | <code>A63517030</code> | BCH_3 ASCII7 | <code>"&#92;u0006-W^&#92;u0010h8&gt;%!"</code> | 52/5 | 3/3 | 0.320155 | 0.042728 | 0.033716 |
| 24070715 | JPEG-75 | not-detected | BCH_4 ASCII7 | <code>x55273565</code> | BCH_4 ASCII7 | <code>"X7&#92;u0005#75;6&#92;u0015"</code> | 15/4 | 4/4 | 1.773739 | 0.364083 | 1.362796 |
| 24070788 | JPEG-5 | correct | BCH_3 ASCII6 | <code>A3080154598</code> | BCH_3 ASCII7 | <code>"pHb&#92;u001dHG8&#93;RQ"</code> | 31/3 | 3/3 | 1.788162 | 0.265001 | 1.677279 |
| 24070789 | JPEG-5 | correct | BCH_3 ASCII6 | <code>A9826503118</code> | BCH_3 ASCII7 | <code>"wI9$gOg&#92;rM&#92;u0007"</code> | 41/3 | 3/3 | 0.377447 | 0.057072 | 0.008821 |
| 24070812 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x767972582</code> | BCH_3 ASCII7 | <code>"x&#92;u001567y?2&#92;u0015&#92;u0018R"</code> | 7/3 | 3/3 | 6.020211 | 1.904762 | 5.702225 |
| 24070817 | JPEG-10 | correct | BCH_3 ASCII5 | <code>LIWRKVCHJFNWBQ</code> | BCH_3 ASCII7 | <code>"+&#92;u0013n&#93;F)c&#92;u00000S"</code> | 25/3 | 3/3 | 1.743383 | 0.250703 | 0.076966 |
| 24070824 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x494793120</code> | BCH_3 ASCII7 | <code>"x49$39'&#92;u0011:0"</code> | 4/3 | 3/3 | 3.614062 | 0.527310 | 4.973876 |
| 24070841 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x441173811</code> | BCH_3 ASCII7 | <code>"&#92;u0018t$1143&#92;u001a19"</code> | 9/3 | 3/3 | 2.870635 | 0.211792 | 0.097124 |
| 24070847 | JPEG-20 | not-detected | BCH_3 ASCII7 | <code>x073425771</code> | BCH_3 ASCII7 | <code>"l6,&#92;u000e!ps/&#95;9"</code> | 32/3 | 3/3 | 0.904791 | 0.192604 | 0.494258 |
| 24070863 | JPEG-50 | not-detected | BCH_3 ASCII7 | <code>x979498272</code> | BCH_3 ASCII7 | <code>"q)t&#91;&#93;&#92;u0011Y&#92;r6$"</code> | 29/3 | 3/3 | 0.490654 | 0.097331 | 0.280031 |
| 24070883 | JPEG-50 | not-detected | BCH_3 ASCII5 | <code>QAPWQAZLBGRQEI</code> | BCH_3 ASCII5 | <code>"AHEVQIVL@GWDLX"</code> | 23/3 | 3/3 | 0.904155 | 0.125311 | 0.432900 |
| 24070888 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x712693170</code> | BCH_3 ASCII7 | <code>"x318693q30"</code> | 4/3 | 3/3 | 5.980741 | 1.753287 | 5.901168 |
| 24070924 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x494689922</code> | BCH_3 ASCII7 | <code>"&#92;u00185946898r7"</code> | 4/3 | 3/3 | 6.633064 | 2.940632 | 4.938953 |
| 24070925 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x514219855</code> | BCH_3 ASCII7 | <code>"851501=85&#92;u001d"</code> | 6/3 | 3/3 | 4.825077 | 1.560739 | 7.951530 |
| 24070959 | JPEG-75 | not-detected | BCH_3 ASCII7 | <code>x602161320</code> | BCH_3 ASCII5 | <code>"^RIPGKPOWPQGZU"</code> | 24/3 | 3/3 | 1.354924 | 0.268049 | 1.023362 |
| 24070990 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x087478006</code> | BCH_3 ASCII7 | <code>"~0&#42;p&#92;u0012Wh!07"</code> | 19/3 | 3/3 | 1.191522 | 0.132900 | 1.889127 |
| 24070995 | PNG | wrong-id | BCH_3 ASCII5 | <code>ZMKAOBPXCLTUJV</code> | BCH_3 ASCII5 | <code>"PMG@&#95;KBQBIQ&#93;^R"</code> | 28/3 | 3/3 | 1.373682 | 0.277887 | 1.438973 |
| 24071008 | JPEG-20 | correct | BCH_3 ASCII5 | <code>JVNRXCEKXXNXFG</code> | BCH_3 ASCII5 | <code>"HVLRXBGKXZNXBW"</code> | 5/3 | 3/3 | 5.351191 | 1.077935 | 2.156447 |

## Run 08

[All files](runs/run-08/) · 21 incorrect reads on 21 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24080312 | JPEG-10 | correct | BCH_5 ASCII7 | <code>x8288903</code> | BCH_3 ASCII5 | <code>"@C&#92;&#92;GOWJKKHXPZY"</code> | 36/5 | 3/3 | 0.766002 | 0.125859 | 1.022732 |
| 24080325 | JPEG-10 | correct | BCH_5 ASCII6 | <code>A57236765</code> | BCH_4 UInt64 | <code>"16233583599322920055"</code> | 38/5 | 4/4 | 0.672027 | 0.162848 | 0.306975 |
| 24080555 | PNG | wrong-id | BCH_4 ASCII7 | <code>x19824302</code> | BCH_4 ASCII7 | <code>"=0&#92;b80u&#92;u0011&lt;Z"</code> | 21/4 | 4/4 | 0.948694 | 0.132959 | 0.669176 |
| 24080650 | JPEG-20 | correct | BCH_4 ASCII7 | <code>x23266319</code> | BCH_4 ASCII7 | <code>"x&#92;u0012&#92;u00032&#92;u001f6319"</code> | 8/4 | 4/4 | 3.537511 | 0.952800 | 1.629383 |
| 24080676 | JPEG-5 | correct | BCH_4 ASCII6 | <code>A008214552</code> | BCH_3 ASCII7 | <code>"!UF&#92;"(d4&#92;u007f&#92;u0002w"</code> | 36/4 | 3/3 | 0.344088 | 0.051933 | 0.408387 |
| 24080777 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x999167345</code> | BCH_3 ASCII7 | <code>"l)%)1q/)&lt;0"</code> | 21/3 | 3/3 | 1.974699 | 0.310144 | 1.161684 |
| 24080804 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A4624306912</code> | BCH_3 ASCII6 | <code>"A0&#92;"20356910"</code> | 5/3 | 3/3 | 5.931627 | 1.110032 | 5.962778 |
| 24080807 | PNG | wrong-id | BCH_3 ASCII6 | <code>A0033294498</code> | BCH_3 ASCII6 | <code>"A2P3S390&lt;99"</code> | 6/3 | 3/3 | 2.031273 | 0.385747 | 0.929593 |
| 24080874 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x348691059</code> | BCH_3 ASCII7 | <code>"z14869q0%9"</code> | 5/3 | 3/3 | 3.386835 | 0.834727 | 5.387989 |
| 24080879 | JPEG-50 | not-detected | BCH_3 ASCII7 | <code>x730913607</code> | BCH_3 ASCII7 | <code>"P=909&#92;u00111607"</code> | 9/3 | 3/3 | 2.276670 | 0.397911 | 0.611224 |
| 24080883 | PNG | wrong-id | BCH_3 ASCII5 | <code>QDNNWKNMTLYDNQ</code> | BCH_3 ASCII5 | <code>"PTNNWK&#91;EWDYPNA"</code> | 14/3 | 3/3 | 1.574610 | 0.362750 | 1.311264 |
| 24080886 | JPEG-50 | correct | BCH_3 ASCII6 | <code>A0059038059</code> | BCH_3 ASCII5 | <code>"PTFAKXH@&#91;A@UL@"</code> | 5/3 | 3/3 | 7.149935 | 1.835655 | 3.961533 |
| 24080896 | JPEG-50 | correct | BCH_3 ASCII5 | <code>FOPXCVNKYWJGVL</code> | BCH_3 ASCII5 | <code>"F&#95;RYKRLKYWJGVL"</code> | 4/3 | 3/3 | 8.078604 | 2.376340 | 6.338344 |
| 24080897 | JPEG-20 | correct | BCH_3 ASCII5 | <code>VKXSLYBPNBHSXF</code> | BCH_3 ASCII5 | <code>"V&#91;ZRHYJ@NBHSX@"</code> | 6/3 | 3/3 | 6.697537 | 1.675688 | 8.774280 |
| 24080902 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A0990381802</code> | BCH_3 ASCII6 | <code>" 09)07:Y800"</code> | 7/3 | 3/3 | 1.926171 | 0.501412 | 1.850530 |
| 24080928 | JPEG-10 | correct | BCH_3 ASCII5 | <code>YJYGUAVQMPRRRB</code> | BCH_3 ASCII5 | <code>"ZJZGUAT&#91;OPRR^@"</code> | 13/3 | 3/3 | 2.699589 | 0.239172 | 3.639390 |
| 24080936 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x688931970</code> | BCH_3 ASCII7 | <code>"x2:8?3q&#92;u001d70"</code> | 5/3 | 3/3 | 5.405481 | 1.317164 | 4.856236 |
| 24080946 | JPEG-30 | correct | BCH_3 ASCII5 | <code>AXGNJEYRCSHXLV</code> | BCH_3 ASCII5 | <code>"QZGNJEYZCSHXHT"</code> | 4/3 | 3/3 | 4.392966 | 0.995918 | 2.916558 |
| 24080947 | JPEG-30 | not-detected | BCH_3 ASCII5 | <code>JOGHLMQQBOJXHF</code> | BCH_3 ASCII5 | <code>"BMCILMQUBKJYHF"</code> | 9/3 | 3/3 | 2.228343 | 0.392432 | 1.016186 |
| 24080986 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x473558537</code> | BCH_3 ASCII7 | <code>"X&#92;u00147350t&#92;u0015?&#92;u0016"</code> | 11/3 | 3/3 | 1.629216 | 0.405491 | 0.404837 |
| 24081009 | JPEG-20 | correct | BCH_3 ASCII5 | <code>RIXPFBMUTLWXZE</code> | BCH_3 ASCII5 | <code>"TI&#92;&#92;RFBMUT&#92;&#92;WYZE"</code> | 4/3 | 3/3 | 6.839818 | 2.560137 | 2.620584 |

## Run 09

[All files](runs/run-09/) · 16 incorrect reads on 16 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24090463 | JPEG-5 | not-detected | BCH_5 ASCII7 | <code>x602850</code> | BCH_5 ASCII6 | <code>"ZW5,&lt;&#42; .&amp;"</code> | 53/5 | 5/5 | 0.367904 | 0.039183 | 0.363912 |
| 24090682 | JPEG-20 | correct | BCH_4 ASCII7 | <code>x38076681</code> | BCH_4 ASCII7 | <code>"x&#92;u0013&#92;u001ax6&#92;"6&#92;u001cX"</code> | 19/4 | 4/4 | 2.551230 | 0.645577 | 1.911913 |
| 24090685 | JPEG-5 | correct | BCH_4 UInt64 | <code>4316069054021934593</code> | BCH_3 ASCII7 | <code>"&#92;u0019o8^1&#92;u00164&lt;&#92;u0011x"</code> | 31/4 | 2/3 | 0.651802 | 0.113250 | 0.391979 |
| 24090739 | JPEG-50 | not-detected | BCH_4 ASCII5 | <code>VZVHEHLNHMBZ</code> | BCH_4 ASCII5 | <code>"WHVLAHANHACX"</code> | 16/4 | 4/4 | 1.333887 | 0.192530 | 1.102515 |
| 24090787 | PNG | wrong-id | BCH_3 ASCII5 | <code>JIBMASTZSCKXPB</code> | BCH_3 ASCII5 | <code>"JQNM@&#91;DUSGYYZB"</code> | 20/3 | 3/3 | 1.463322 | 0.203407 | 0.213472 |
| 24090809 | JPEG-10 | correct | BCH_3 ASCII7 | <code>x426158707</code> | BCH_3 ASCII7 | <code>":5@W&#92;u0011&#92;"&#92;u0019'0!"</code> | 26/3 | 3/3 | 1.103669 | 0.157148 | 0.215967 |
| 24090846 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x572122392</code> | BCH_3 ASCII7 | <code>"&#124;7&#92;u007f2120&#92;"92"</code> | 4/3 | 3/3 | 4.999929 | 1.554825 | 5.228984 |
| 24090855 | JPEG-75 | not-detected | BCH_3 ASCII6 | <code>A7503040748</code> | BCH_3 ASCII6 | <code>" ?5BY440148"</code> | 12/3 | 3/3 | 2.243425 | 0.551557 | 0.578030 |
| 24090874 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x139552286</code> | BCH_3 ASCII7 | <code>"lqw)u5268g"</code> | 10/3 | 3/3 | 3.379251 | 0.594086 | 1.961657 |
| 24090886 | JPEG-50 | correct | BCH_3 ASCII6 | <code>A1212598044</code> | BCH_3 ASCII6 | <code>"A13Q25):0&lt;4"</code> | 4/3 | 3/3 | 5.828718 | 1.704835 | 3.158538 |
| 24090910 | JPEG-50 | correct | BCH_3 ASCII7 | <code>x599475881</code> | BCH_3 ASCII7 | <code>"x5)14558&#92;u00101"</code> | 4/3 | 3/3 | 7.046378 | 2.047638 | 8.499403 |
| 24090927 | JPEG-75 | not-detected | BCH_3 ASCII7 | <code>x075159632</code> | BCH_3 ASCII7 | <code>"Vd&#92;u0015$Y6Azw="</code> | 36/3 | 3/3 | 0.511858 | 0.094313 | 0.305649 |
| 24090952 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x379702442</code> | BCH_3 ASCII7 | <code>"x37=70&#92;u0012642"</code> | 4/3 | 3/3 | 6.902544 | 1.935756 | 10.305916 |
| 24090977 | JPEG-5 | correct | BCH_3 ASCII5 | <code>HVSHTRUMITFBRU</code> | BCH_3 ASCII5 | <code>"BXGQRQSCZLPNHD"</code> | 43/3 | 3/3 | 0.123321 | 0.024027 | 0.114486 |
| 24090984 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x919593405</code> | BCH_3 ASCII7 | <code>"X95959&#92;u00174&#124;5"</code> | 4/3 | 3/3 | 8.100082 | 2.651415 | 11.346933 |
| 24091006 | JPEG-30 | correct | BCH_3 ASCII7 | <code>x874105716</code> | BCH_3 ASCII7 | <code>"~87%1 56&#92;u0015&#92;u0016"</code> | 9/3 | 3/3 | 5.018859 | 1.297065 | 6.853286 |

## Run 10

[All files](runs/run-10/) · 15 incorrect reads on 15 sources.

| Seed | File | PNG | Embedded scheme and type | Expected | Recovered scheme and type | Recovered | Errors | Distance | Mean | P10 | Scheme min |
| ---: | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 24100323 | JPEG-20 | incompatible | BCH_5 ASCII5 | <code>YLPXFTLYP</code> | BCH_3 ASCII5 | <code>"^LPQ&#95;VLK@RPHKB"</code> | 21/5 | 3/3 | 0.701944 | 0.103187 | 0.104274 |
| 24100373 | JPEG-5 | correct | BCH_5 ASCII6 | <code>A62840492</code> | BCH_3 ASCII7 | <code>"'AS9i&#92;u000e59S&#92;u001f"</code> | 36/5 | 3/3 | 0.415866 | 0.034865 | 0.032982 |
| 24100578 | JPEG-20 | correct | BCH_4 ASCII5 | <code>QPFKKGIXFDTH</code> | BCH_4 ASCII5 | <code>"QUFIKDIXFF&#92;&#92;H"</code> | 9/4 | 4/4 | 3.619561 | 0.782168 | 2.894685 |
| 24100635 | JPEG-20 | not-detected | BCH_4 ASCII7 | <code>x80955932</code> | BCH_4 ASCII7 | <code>"^7&#92;f1!':0'"</code> | 26/4 | 4/4 | 0.927455 | 0.262270 | 0.269291 |
| 24100711 | PNG | wrong-id | BCH_4 ASCII6 | <code>A892249404</code> | BCH_4 ASCII6 | <code>"#0&#92;"0R&amp;-535"</code> | 20/4 | 4/4 | 1.333696 | 0.275344 | 0.287120 |
| 24100779 | PNG | wrong-id | BCH_3 ASCII7 | <code>x498337492</code> | BCH_3 ASCII7 | <code>"M89&lt;;q9&lt;y2"</code> | 18/3 | 3/3 | 1.429643 | 0.290245 | 1.213021 |
| 24100820 | JPEG-20 | correct | BCH_3 ASCII6 | <code>A3820924173</code> | BCH_3 ASCII6 | <code>"A30209761U1"</code> | 6/3 | 3/3 | 7.250166 | 1.489281 | 7.358365 |
| 24100824 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x822682107</code> | BCH_3 ASCII7 | <code>"xx2:68r!27"</code> | 4/3 | 3/3 | 6.097028 | 2.152951 | 5.733783 |
| 24100848 | JPEG-20 | correct | BCH_3 ASCII5 | <code>DCXHUFOTHIYXCM</code> | BCH_3 ASCII5 | <code>"DKXHUNOTIIYXCM"</code> | 4/3 | 3/3 | 5.839727 | 1.812637 | 1.321137 |
| 24100854 | JPEG-30 | correct | BCH_3 ASCII6 | <code>A6529480832</code> | BCH_3 ASCII6 | <code>"A61:1,88812"</code> | 5/3 | 3/3 | 5.519014 | 1.611564 | 8.173870 |
| 24100924 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x185538532</code> | BCH_3 ASCII7 | <code>"h3855k8%32"</code> | 7/3 | 3/3 | 5.158824 | 0.864294 | 0.586895 |
| 24100987 | PNG | wrong-id | BCH_3 ASCII7 | <code>x825717249</code> | BCH_3 ASCII7 | <code>"8^&#92;u0012?39W6t&#92;u001d"</code> | 22/3 | 3/3 | 1.140302 | 0.193328 | 1.237725 |
| 24100998 | JPEG-5 | correct | BCH_3 ASCII6 | <code>A3931100962</code> | BCH_3 ASCII7 | <code>"&#92;u001bKJ&#92;u001e.u&#92;u0001!z&#92;u0010"</code> | 31/3 | 3/3 | 0.255352 | 0.056918 | 0.076907 |
| 24101000 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x209286490</code> | BCH_3 ASCII7 | <code>"z2&#96;!6(64&#92;u00190"</code> | 7/3 | 3/3 | 5.330718 | 1.103348 | 0.089918 |
| 24101002 | JPEG-20 | correct | BCH_3 ASCII7 | <code>x462325581</code> | BCH_3 ASCII5 | <code>"^@&#92;&#92;YFISHRJ@UAS"</code> | 15/3 | 3/3 | 2.248126 | 0.299038 | 3.743047 |
