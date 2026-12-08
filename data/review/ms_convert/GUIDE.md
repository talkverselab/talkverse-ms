# 인도네시아어 → 말레이어 바꾸기 지침 (2026-12-08, 사용자 「인도네시아 앱을 그대로 복사하고 리뷰식으로 말레이어로 바꿔줘」)

이 저장소는 인도네시아어앱을 그대로 옮긴 것이다. 자료 안의 인도네시아어를 **말레이시아 표준 말레이어(Bahasa Melayu Malaysia)** 로 한 줄씩 검토해 바꾼다.
「리뷰식」 = 줄마다 원문을 읽고 ① 말레이어로도 자연스러우면 그대로 두고 ② 다르면 고치고 ③ 무엇을 왜 바꿨는지 기록한다.

## 바꾸는 것 / 바꾸지 않는 것 (회화 편 파일 `assets/data/dialogues/R*/<주제>/*.json`)
- 바꿈: 턴의 `id`(목표어 문장 — 칸 이름은 코드 때문에 `id` 그대로 둔다), `expressions`, `expression_notes[].id`·`.ko`, `speakers`, 한국어 칸 `title`·`scene`·`kick`·턴 `ko`·`note` 는 **인도네시아 것이 드러날 때만**(지명·화폐·음식·인도네시아 문법 설명).
- 그대로: `num`·`speaker`·`emotion`·`tags`·`free`·`region`·`island`·`kind`·`part`·`register`·편 `id`·`written_by`, 편 수·턴 수·턴 순서, 이야기와 웃음 포인트(kick), 한국어 뜻(말레이어 문장이 바뀌어 뜻이 달라질 때만 `ko` 를 맞춘다).
- 건드리지 않음: `rd`(한글 독음)·`lemmas` — 나중에 도구로 다시 만든다.
- 파일 맨 위에 `"lang": "ms"` 를 넣는다(이미 있으면 그대로).
- 레벨에 맞게: 그 편의 쉬운 정도를 유지한다. 원문보다 어려운 낱말을 쓰지 않는다. 한 턴 낱말 수도 원문과 비슷하게.

## 말씨
- 기준은 쿠알라룸푸르 젊은 층의 **자연스러운 입말**(친구 사이) / 표준 정중체(가게·직장 윗사람). 지역 방언(클란탄·사바 등)·지나친 속어는 쓰지 않는다.
- 대명사: 친한 친구 `aku`/`kau`(구어 `kau`), 덜 친한 또래·썸·연인 `saya`/`awak`, 윗사람·손님 `saya` + `encik`/`puan`/`cik`/이름. 인니 `gue/lo` → `aku/kau`, `kamu` → `awak`(또는 친구면 `kau`), `Anda` → `anda`/`encik`·`puan`.
- 입말 표지: `nggak/gak/enggak/ga` → `tak`, `udah` → `dah`, `aja` → `je`, `banget` → `sangat`·`sungguh`·`betul-betul`(친구 입말이면 `gila`), `dong/sih/deh/kok` → 문맥에 맞게 `lah`·`kan`·`pun`·`ke`·`tu` 또는 없앰, `ayo/yuk` → `jom`, `gimana` → `macam mana`, `kayaknya` → `nampaknya`·`rasanya`·`macam`, `lagi`(~하는 중) → `tengah`, `ngomong/bilang` → `cakap`·`kata`·`beritahu`, `ngobrol` → `sembang`·`berbual`, `mau` → `nak`(입말)·`mahu`(정중), `bisa` → `boleh`·`dapat`, `aku nggak tahu` → `aku tak tahu`.
- 꼭 피할 「같은 꼴 다른 뜻」(인니 → 말레이에서 다른 뜻/금기):
  `bisa`(말레이 = 독) → `boleh`/`dapat` · `butuh`(말레이에서 비속어) → `perlu` · `percuma`(말레이 = 공짜) → 「소용없다」는 `sia-sia`·`tak guna` · `senang`(말레이 = 쉽다) → 「기쁘다」는 `gembira`·`seronok`·`suka` · `pusing`(말레이 = 돌다) → `pening` · `semalam`(말레이 = 어제) → 「어젯밤」은 `malam tadi`, 「어제」는 `semalam` · `kemarin` → `semalam` · `lucu`(말레이 = 이상한/웃긴 둘 다) → 「웃기다」는 `kelakar`·`lawak` · `budak`(말레이 = 아이) · `jemput`(말레이 = 초대하다) → 「데리러 가다」는 `ambil` · `seronok`/`kacau`/`bosan` 뜻 확인.
- `melamar`(청혼) → `meminang`.
- 낱말: `pacar` → `teman lelaki`/`teman wanita`(입말 `pakwe`/`awek`은 쓰지 않음) · `cowok/cewek` → `lelaki/perempuan` · `ganteng` → `kacak` · `keren` → `hebat`·`best` · `capek` → `penat` · `teman` → `kawan` · `kantor` → `pejabat` · `kamar` → `bilik` · `mobil` → `kereta` · `kereta`(기차) → `tren`·`LRT`·`KTM` · `motor` → `motosikal` · `uang` → `duit`(입말)·`wang` · `toko` → `kedai` · `HP` → `telefon` · `bus` → `bas` · `taksi` → `teksi` · `polisi` → `polis` · `dokter` → `doktor` · `apotek` → `farmasi` · `universitas` → `universiti` · `mahasiswa` → `pelajar universiti` · `SMA` → `sekolah menengah` · `makan siang` → `makan tengah hari` · `sore` → `petang` · `besok` → `esok` · `nonton` → `tengok` · `lihat` 그대로 · `kasih` → `bagi` · `sakit perut` 그대로 · `permisi` → `tumpang lalu`(지나갈 때)·`maaf`(부를 때) · `oke` → `okey` · `halo` → `helo`·`hai`.
- 철자: `-tas` → `-ti`(`kualitas` → `kualiti`, `aktivitas` → `aktiviti`) · `musik` → `muzik` · `Agustus` → `Ogos` · `Juni/Juli` → `Jun/Julai` · `Desember` → `Disember` · 요일 `Senin` → `Isnin`, `Kamis` → `Khamis`, `Jumat` → `Jumaat`, `Minggu`(일요일) → `Ahad`.
- 호칭: `Pak` → `Encik`(공식)·`Pak Cik`(나이 든 이웃) · `Bu` → `Puan`·`Mak Cik` · `Mas` → `Bang`/`Abang` · `Mbak` → `Kak`/`Kakak` · `Om/Tante` → `Pak Cik/Mak Cik`.
- 돈: 루피아 → 링깃(`RM`). 금액은 말레이시아 물가로 바꾼다(커피 RM6, 점심 RM12 식). 한국어 칸의 「루피아」도 「링깃」으로.

## 등장인물·장소 (모든 편 같게 — 바꾸지 말 것)
| 인니 | 말레이 | 비고 |
|---|---|---|
| Ayu | Ayu | 그대로 — 말레이시아에도 흔한 이름, 「Ayu = 예쁘다」 농담이 살아 있음 |
| Dimas | Hafiz | |
| Nadia | Nadia | 그대로 |
| Raka | Amir | |
| Bu Sri | Mak Cik Rosnah | 대사에서 부를 때 `Mak Cik` |
| Pak Darto | Pak Cik Hamid | 대사에서 부를 때 `Pak Cik` |
| Pelayan | Pelayan | |
| Petugas | Pegawai | |
| Sopir | Pemandu | |
| Pedagang | Peniaga | |
| Rekan kerja | Rakan sekerja | |
| Kasir | Juruwang | |
| Apoteker | Ahli farmasi | |
| Pemilik toko | Tauke kedai | |
| Turis | Pelancong | |
| Bapak | Encik | |
| Sinta | Sofea | |
| (표에 없는 인니 이름) | 말레이시아에 흔한 이름 | 고르면 로그 `doubt` 에 적는다 |
- 이름은 대사(`id`)·한국어 칸(`ko`·`title`·`scene`·`kick`·`note`) 모두에서 바꾼다. `{name}` 은 그대로.
- 지명: Jakarta → Kuala Lumpur(KL) · Surabaya → Johor Bahru · Jogja/Yogyakarta → Melaka · Bandung → Ipoh · Bali → Langkawi · Malang → Cameron Highlands · Solo → Kuching · Indonesia(나라 자체를 말할 때) → Malaysia, 「인도네시아」 → 「말레이시아」. 이야기가 「외국인이 인도네시아에 온」 설정이면 말레이시아로.
- 음식: 이야기에 필요한 음식은 말레이시아에서 흔한 것으로 — `bakso` → `mi bebola`(또는 `mee sup`), `martabak` → `murtabak`, `soto` → `soto`(그대로, 조호르 음식), `sate` → `satay`, `nasi goreng`·`rendang`·`tempe`·`tahu` 그대로, `gado-gado` → `rojak`, `warteg` → `kedai makan`/`warung`, `es teh` → `teh ais`/`teh tarik`, `indomie` → `mi segera`. 가게·앱: `Indomaret/Alfamart` → `7-Eleven`/`kedai serbaneka`, `Gojek` → `Grab`, `ojek` → `Grab`(오토바이 택시가 꼭 필요하면 `teksi motosikal`), `TransJakarta/KRL` → `LRT`/`MRT`/`bas`.

## 기록 (리뷰)
편마다 `data/review/ms_convert/log/<편 id>.json` 을 쓴다:
```json
{"ep": "l1_27", "file": "assets/data/dialogues/R1/friends/l1_27.json", "turns": 8, "same": 3,
 "changes": [{"where": "turn 1", "before": "...", "after": "...", "why": "kayaknya → nampaknya(말레이 입말)"},
             {"where": "title", "before": "...", "after": "...", "why": "인물 이름"}],
 "doubt": ["턴 5: 확신 낮음 — ..."]}
```
- `same` = 고치지 않은 턴 수. 확신이 낮은 줄은 `doubt` 에 적는다(지어내지 말고 표시).
- JSON 은 `ensure_ascii=False`, 들여쓰기는 원래 파일과 같게(원래 한 칸 들여쓰기면 그대로). 고친 뒤 파일이 JSON 으로 읽히는지 확인.
