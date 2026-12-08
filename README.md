# MoMo City · Đội Core Service
 
> **⚠️ Dự án không còn được sử dụng (unused).**
> Đây là bản minigame thử nghiệm làm cho gian hàng của đội Core Service tại MoMo TechDay 2026, nhưng **không được dùng tại sự kiện** — đội đã chuyển sang một game khác.
> Repo được giữ lại để tham khảo, không còn được cập nhật.
 
Game 3D low-poly chơi trên điện thoại. Mỗi lượt chơi dài 2 phút 15 giây; người chơi tìm hiểu ba mảng việc của đội Core Service qua ba chương. Toàn bộ game nằm trong **một file HTML**, không cần server, không có bước build, không thu thập dữ liệu.
 
---
 
## Ba chương
 
| Chương | Chủ đề | Người chơi làm gì | Hạng A từ |
|---|---|---|---|
| **1 · User Profile** | Hồ sơ người dùng, đọc / ghi, Primary – Replica – Cache | Dựng tháp Primary, làm đường tới các nhà, mở Replica và Cache để chia tải đọc lúc cao điểm Tết | 230 điểm |
| **2 · User Connection** | Mạng lưới bạn bè, đường đi ngắn nhất, quyền riêng tư | Vuốt theo sợi dây bạn bè để nối người hỏi tới người họ muốn tìm, đi đường ngắn nhất và tránh người bật riêng tư | 260 điểm |
| **3 · CDP** | Gom dữ liệu, phân nhóm khách, chiến dịch đúng người | Nối các nguồn dữ liệu về Đài CDP rồi gửi chiến dịch theo khu vực, tôn trọng khách từ chối nhận quảng cáo | 270 điểm |
 
Cuối mỗi ván có **một câu hỏi trắc nghiệm** (bốc ngẫu nhiên, không lặp lại câu của ván trước) và bảng xếp hạng S / A / B / C.
 
### Bốc chương và nhận quà
 
- Lần đầu mở game, mỗi điện thoại **bốc ngẫu nhiên một chương** và giữ chương đó: chương 1 là 45%, chương 3 là 35%, chương 2 là 20%.
- Người chơi vẫn chơi được mọi chương qua mục *Chọn chương khác*, nhưng **chỉ chương được bốc mới tính quà**.
- Đạt hạng **A trở lên** ở chương được bốc thì màn kết quả hiện khung *Đủ điều kiện nhận quà* kèm đồng hồ chạy theo giây (để trạm biết không phải ảnh chụp màn hình).
- Nhân viên trạm **giữ nút 2 giây** trên chính điện thoại đó để xác nhận đã phát quà. Sau đó máy ghi *Đã nhận quà lúc …* và không nhận lần hai.
 
---
 
## Cấu trúc thư mục
 
```
.
├── public/                       ← thư mục được deploy
│   ├── index.html                ← game (bản chính, tải three.js từ cdnjs)
│   ├── momo-city-offline.html    ← cùng game, gói sẵn three.js và icon trong một file
│   ├── site.webmanifest          ← để "Thêm vào màn hình chính"
│   └── icons/                    ← favicon và icon ứng dụng
├── scripts/
│   └── build_offline.py          ← tạo lại bản offline từ index.html
├── render.yaml                   ← cấu hình deploy Render (Blueprint)
├── THIRD_PARTY_NOTICES.md        ← thư viện, phông chữ, nguồn tham khảo
└── README.md
```
 
**`public/index.html` là mã nguồn duy nhất.** Mọi chỉnh sửa làm ở file này, sau đó chạy lại script để cập nhật bản offline (xem bên dưới).
 
### Nên dùng bản nào?
 
| | `index.html` | `momo-city-offline.html` |
|---|---|---|
| Dung lượng | ~335 KB | ~940 KB |
| Cần mạng tới cdnjs | Có | **Không** |
| Phông Lexend (Google Fonts) | Có, nếu có mạng | Có, nếu có mạng; không thì dùng phông hệ thống |
| Mở trực tiếp bằng cách bấm đúp file | Không ổn định | **Được** |
 
Dùng `index.html` làm link chính. Giữ `momo-city-offline.html` làm phương án dự phòng khi wifi ở sự kiện chặn cdnjs, hoặc để chép vào máy trình diễn chạy không cần mạng.
 
---
 
## Chạy thử trên máy
 
```bash
cd public
python3 -m http.server 8000
# mở http://localhost:8000 (bản chính) hoặc http://localhost:8000/momo-city-offline.html
```
 
Bản offline cũng mở được bằng cách bấm đúp vào file.
 
Để thử trên điện thoại thật, cho máy tính và điện thoại vào cùng wifi rồi mở `http://<IP-máy-tính>:8000` trên điện thoại.
 
---
 
## Deploy
 
Game là site tĩnh, host ở đâu cũng được. Hướng dẫn dưới đây dùng **Render Static Site** (miễn phí, phục vụ qua CDN, **không bị tắt khi không có truy cập** như Web Service miễn phí).
 
### Cách 1: Blueprint (dùng `render.yaml` có sẵn)
 
1. Đẩy repo này lên GitHub.
2. Trên Render: **New → Blueprint**, chọn repo.
3. Render đọc `render.yaml` và tạo static site `momo-city` phục vụ thư mục `public/`.
 
### Cách 2: Tạo tay
 
1. Trên Render: **New → Static Site**, chọn repo. (Không chọn *Web Service*.)
2. **Build Command:** `echo "no build"`
3. **Publish Directory:** `public`
 
Mỗi lần đẩy commit mới lên nhánh chính, Render tự deploy lại. `render.yaml` đặt `Cache-Control: no-cache` cho các file HTML để điện thoại luôn nhận bản mới nhất khi tải lại trang.
 
### Host khác
 
Bất kỳ dịch vụ host tĩnh nào (Netlify, Cloudflare Pages, GitHub Pages, máy chủ nội bộ…) cũng được: chỉ cần phục vụ nội dung thư mục `public/`. Lưu ý gói Hobby của Vercel chỉ cho phép dùng cá nhân, phi thương mại.
 
---
 
## Cập nhật bản offline
 
Sau mỗi lần sửa `public/index.html`:
 
```bash
python3 scripts/build_offline.py                         # tự tải three.js r128 từ cdnjs
# hoặc, nếu đã có sẵn file three.js r128:
python3 scripts/build_offline.py đường/dẫn/three.min.js
```
 
Script chỉ dùng thư viện chuẩn của Python 3, không cần cài thêm gì.
 
---
 
## Chỉnh nhanh
 
Các thông số nằm trong `public/index.html` (nhớ chạy lại script offline sau khi sửa):
 
| Muốn đổi | Tìm dòng | Ghi chú |
|---|---|---|
| Bật / tắt bốc chương ngẫu nhiên | `const RANDOM_DRAW = true;` | `false`: ai cũng vào chương 1 (chế độ demo) |
| Tỉ lệ bốc chương | `const DRAW_WEIGHT = {1: 45, 3: 35, 2: 20};` | Đặt `0` để không bao giờ bốc trúng chương đó |
| Điểm từng hạng, thời lượng mỗi chương | `const CHAPTERS = {` | `rank: {S, A, B}` và `dur` (giây) |
| Hạng được nhận quà | `GIFT_RANKS = ['S', 'A']` | |
| Câu hỏi cuối game | `const QUIZ =` (chương 1), `QUIZ2` (chương 2), `QUIZ4` (chương 3) | Đáp án đúng luôn đặt ở vị trí đầu tiên trong dữ liệu; game tự xáo khi hiển thị |
 
### Đường dẫn đặc biệt
 
| Thêm vào cuối link | Tác dụng |
|---|---|
| `#ch1`, `#ch2`, `#ch3` | Mở thẳng một chương (để luyện tập; quà vẫn chỉ tính ở chương được bốc) |
| `#lite` / `#full` | Ép bật / tắt chế độ đồ hoạ nhẹ |
| `#reset` | Xoá chương được bốc, điểm, trạng thái nhận quà và hướng dẫn trên máy đó |
 
---
 
## Nhận diện TechDay '26
 
Theo *TECHDAY '26 Guideline & Asset Toolkit*:
 
- **Logo MoMo × TechDay '26** ở góc trên bên trái màn bắt đầu và màn giới thiệu.
- **Khối tên + tagline** *Imagine The Future Workspace · Human centered ✦ AI powered*: cạnh logo ở đầu màn bắt đầu, và ở chân màn kết quả kèm biểu tượng AI Keycaps (bản phẳng). Cả hai dẫn về **techday.momo.vn**.
- **Màn Giới thiệu** dành cho TechDay: Tech Contest · TechDay · MoMo Talent 2027 và link techday.momo.vn. Thông tin tác giả nằm sau nút (i) nhỏ ở góc trên.
- **Màu giao diện:** Pink+1 `#f95396` (nút chính, khung nhận quà, điểm nhấn), MoMo Pink `#a50064` (chỉ cho chữ nhỏ trên nền sáng), Blue `#3f8fed`, Cyan `#32beff`. Thế giới 3D giữ màu riêng.
- **Không dùng dải chuyển màu (gradient) trong giao diện.** Ngoại lệ duy nhất: nút xác nhận phát quà, với gradient rất nhẹ.
- **Phông chữ:** bộ nhận diện dùng MoMo Trust Display / MoMo Trust Sans (phông riêng của MoMo). Game tạm dùng Lexend; có webfont MoMo Trust thì thay trong thẻ `<link>` phông và thuộc tính `font` của `body`.
- Gửi **BMC QC** duyệt trước khi chia sẻ link công khai.
 
---
 
## Dữ liệu và quyền riêng tư
 
- Game **không gửi dữ liệu về đâu cả**. Không có tài khoản, không có analytics.
- Mọi trạng thái lưu trong `localStorage` của trình duyệt trên chính điện thoại, với tiền tố `momo-`: `drawn` (chương được bốc), `best` (điểm cao nhất), `elig` (đủ điều kiện nhận quà), `claim` (đã nhận quà), `tutdone` (đã xem hướng dẫn), `lastq` (câu hỏi vừa hỏi), `gfx` (chế độ đồ hoạ).
- Bản `index.html` tải three.js từ cdnjs (Cloudflare) và phông chữ từ Google Fonts, nên hai dịch vụ này thấy địa chỉ IP của người chơi. Bản offline không gọi tới cdnjs.
 
---
 
## Thiết bị và hiệu năng
 
- Thiết kế cho điện thoại dọc; trên máy tính vẫn chơi được bằng chuột.
- **Chế độ đồ hoạ nhẹ** (công tắc ở màn hình bắt đầu, hoặc `#lite`): tắt bóng đổ, giảm độ phân giải, giới hạn 30 khung hình/giây. Tự bật khi trình duyệt báo máy có từ 4 GB RAM trở xuống (Chrome trên Android); với máy khác, nếu game chạy chậm thì tự giảm độ nét và gợi ý bật chế độ này.
- Game tôn trọng cài đặt *giảm chuyển động* của hệ điều hành.
 
---
 
## Checklist trước ngày TechDay *(lưu lại để tham khảo, không còn áp dụng)*
 
- [ ] `RANDOM_DRAW = true` trong bản đã deploy.
- [ ] Mở link trên vài điện thoại thật (ít nhất một iPhone và một Android), chơi hết một ván mỗi chương.
- [ ] Thử mạng wifi của sự kiện: nếu không tải được game, chuyển sang link `…/momo-city-offline.html`.
- [ ] Chuẩn bị mã QR dẫn tới link game.
- [ ] Hướng dẫn nhân viên trạm cách xác nhận phát quà: kiểm tra đồng hồ trong khung *Đủ điều kiện nhận quà* đang chạy, rồi giữ nút 2 giây.
- [ ] Lưu ý: trạng thái quà lưu trên trình duyệt, nên người chơi có thể bốc lại chương bằng tab ẩn danh, xoá dữ liệu trình duyệt hoặc `#reset`. Nếu quà có giá trị, trạm nên ghi lại người đã nhận (ví dụ theo thẻ nhân viên).
 
---
 
## Tác giả
 
**Bùi Việt Dũng** · Team Core Service
 
Đồ hoạ 3D tham khảo từ game [Rune Race](https://github.com/QingTian1927/rune-race).
