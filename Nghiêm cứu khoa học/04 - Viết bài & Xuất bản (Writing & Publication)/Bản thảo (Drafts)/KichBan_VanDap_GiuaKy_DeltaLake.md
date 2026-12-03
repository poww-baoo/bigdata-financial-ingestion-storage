# KỊCH BẢN VẤN ĐÁP BÁO CÁO GIỮA KỲ — DELTA LAKE (PVLDB 2020)

- **Môn học:** Phương pháp nghiên cứu khoa học trong CNTT (Lớp `DCT123C4`)
- **Giảng viên hướng dẫn:** Thầy Vũ Ngọc Thanh Sang
- **Bài báo:** *Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores* (Armbrust et al., *PVLDB*, 2020)
- **Mục tiêu:** Trình bày gọn trong **3–5 phút** + trả lời chắc tay mọi câu hỏi xoáy về **minh chứng Scopus/WoS, kiến trúc Delta Lake, 3 hình vẽ (kèm code), và phản biện khoa học**.

---

## PHẦN 1: BÀI GIỚI THIỆU NGẮN GỌN, DỄ HIỂU (~2 PHÚT)

> *"Em chào thầy ạ. Hôm nay em xin trình bày ngắn gọn báo cáo giữa kỳ của nhóm về bài báo **'Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores'** (Armbrust và cộng sự, đăng trên **PVLDB 2020**, thuộc **Scopus Q1**, **Web of Science** và **CORE A\***, ISSN `2150-8097`).*
>
> *Về bản chất, bài báo giải quyết bài toán chọn giữa hai hệ thống dữ liệu:*
> - ***Data Lake** (như Amazon S3 lưu file Parquet) thì **rất rẻ và dùng định dạng mở**, nhưng **không có giao dịch ACID** nên dễ hỏng dữ liệu khi lỗi giữa chừng, đọc nhầm dữ liệu dở dang và tìm file rất chậm khi có hàng triệu file.*
> - ***Data Warehouse** (như Snowflake, BigQuery) thì **có ACID và chạy nhanh**, nhưng **rất đắt**, bị khóa định dạng độc quyền và kém hỗ trợ AI/Machine Learning.*
>
> *Giải pháp của **Delta Lake** là khai sinh mô hình **Data Lakehouse** — giữ nguyên dữ liệu dạng file cột mở **Parquet** trên kho đám mây giá rẻ, không cần dựng thêm server quản lý, mà chỉ đặt thêm một thư mục sổ cái **`_delta_log`** với 4 cơ chế chính:*
> 1. ***Write-Ahead Log (WAL):** Ghi file xong xuôi mới chốt sổ JSON → đảm bảo **ACID** và hỗ trợ **Time Travel**.*
> 2. ***OCC (Kiểm soát đồng thời lạc quan):** Cho nhiều tiến trình ghi song song mà không ghi đè mất dữ liệu của nhau.*
> 3. ***Checkpoint mỗi 10 commit:** Gộp log thành 1 file Parquet tổng kết → đọc siêu dữ liệu hằng số **$O(1)$**, giúp bảng **1 triệu phân vùng** phản hồi dưới **10 giây** (thay vì hơn 1 giờ như Hive/Presto).*
> 4. ***Data Skipping & Z-Ordering:** Ghi sẵn `min/max` ngoài log và gom cụm đa chiều để bỏ qua **44%–67%** file không liên quan khi lọc.*
>
> *Về phần trực quan hóa, nhóm tự lập trình vẽ lại hoàn toàn không chụp màn hình:*
> - ***Hình 1 (Graphviz):** Vẽ lại Figure 1 so sánh kiến trúc cũ 3 hệ thống tách rời với kiến trúc hợp nhất Data Lakehouse của Delta Lake.*
> - ***Hình 2 (Matplotlib):** Vẽ lại Figure 6 đo thời gian chạy **TPC-DS 1 TB** — Delta Lake chỉ mất **0.93 giờ**, nhanh nhất so với Databricks Parquet (**0.99h**), Spark bên thứ ba (**1.44h**) và Presto (**3.76h**).*
> - ***Hình 3 (Hình nhóm tự đề xuất mới):** Từ số liệu Hình 2, nhóm vẽ thêm biểu đồ kép tính trực tiếp **Hệ số tăng tốc** và **% Thời gian tiết kiệm** so với mốc Presto — cho thấy ngay Delta Lake **nhanh gấp 4.04 lần** và **tiết kiệm 75.3% thời gian**, tương ứng giảm ~75% chi phí thuê server AWS tính theo giờ.*
>
> *Về phản biện, bên cạnh ưu điểm lớn, nhóm cũng chỉ ra 4 giới hạn của Delta Lake: ACID chỉ áp dụng trong **1 bảng đơn lẻ**, cơ chế **OCC** dễ xung đột khi nhiều luồng ghi vào cùng 1 phân vùng, độ trễ streaming còn phụ thuộc Object Store (**50–200ms**), và cần chạy lệnh **`VACUUM`** định kỳ để dọn file cũ tránh phình dung lượng.*
>
> *Phần trình bày tóm tắt của em đến đây là hết, em xin mời thầy đặt câu hỏi ạ."*

---

## PHẦN 2: BẢNG SỐ LIỆU "TỦ" CẦN NHỚ TRONG 30 GIÂY

| Hạng mục | Con số / Thông tin chính xác |
|---|---|
| **Ấn phẩm & Năm** | *PVLDB*, Vol. 13, No. 12, pp. 3411–3424, **08/2020** |
| **Mã định danh** | ISSN `2150-8097` · DOI `10.14778/3415478.3415560` · Scopus ID `21100199855` |
| **Xếp hạng** | Scopus **Q1** (4 lĩnh vực CS) · WoS Core Collection (CPCI-S, ESCI) · **CORE A\*** |
| **Chỉ số uy tín** | CiteScore **7.5 – 8.2** · h-index **204** · SJR **2.1 – 2.8** |
| **Cụm thử nghiệm** | AWS: **1 Master + 8 Workers `i3.2xlarge`** (8 vCPU, 61 GiB RAM, SSD NVMe) |
| **TPC-DS 1 TB (Fig 6)** | Delta Lake **0.93h** · DB Parquet **0.99h** · 3rd-Party Spark **1.44h** · Presto **3.76h** |
| **Hình 3 (Đề xuất)** | Speedup: **4.04×** (vs Presto), **1.55×** (vs 3rd-Party Spark) · Tiết kiệm: **75.3%** |
| **Mở rộng phân vùng** | **1.000.000 partitions**: Delta Lake **< 10 giây** vs Hive/Presto **> 1 giờ / OOM** |
| **Z-Ordering (Fig 5)** | Bỏ qua đồng đều **44% – 67%** trên cả 4 cột mạng (vs Global Sort: 99% cột 1, 0% 3 cột sau) |
| **Chi phí ghi (400 GB)** | Delta Lake **~575s** vs Parquet thuần **~560s** (chênh lệch không đáng kể) |
| **Checkpoint** | Mỗi **10 commits** tạo 1 file `.checkpoint.parquet` -> đọc metadata **$O(1)$** |

---

## PHẦN 3: 15 CÂU HỎI VẤN ĐÁP THẦY HAY HỎI & CÁCH TRẢ LỜI

### Nhóm A — Minh chứng học thuật & Quy trình chọn bài

**Câu 1: Làm sao em chắc chắn bài báo này thuộc Scopus và Web of Science? Em kiểm chứng ở đâu?**
> **Trả lời:** Em tra cứu trực tiếp bằng mã **ISSN `2150-8097`** trên 3 cổng chính thức:
> 1. Trên **Scopus Preview** (`scopus.com/sourceid/21100199855`): xác nhận *Proceedings of the VLDB Endowment* được lập chỉ mục liên tục từ 2008 đến nay (Active).
> 2. Trên **ScimagoJR**: xác nhận xếp hạng **Q1** ở cả 4 nhóm ngành Khoa học Máy tính, h-index 204.
> 3. Trên **Clarivate Master Journal List** (`mjl.clarivate.com`): xác nhận thuộc **Web of Science Core Collection** (CPCI-S và ESCI).

**Câu 2: Phân biệt giúp thầy phần nào là của tác giả bài báo, phần nào là đóng góp/phân tích của nhóm em?**
> **Trả lời:**
> - **Của tác giả:** Kiến trúc `_delta_log`, thuật toán OCC/Checkpointing/Z-Order, và các số liệu đo đạc thực nghiệm gốc (0.93h, 0.99h, 1.44h, 3.76h; 1 triệu partitions <10s; 44–67% Z-Order).
> - **Của nhóm em:** (1) Hệ thống hóa lại theo khung 10 tiêu chí NCKH; (2) Tự lập trình vẽ lại Hình 1 (Graphviz) và Hình 2 (Matplotlib) có Việt hóa và cải tiến trực quan; (3) Tự đề xuất và lập trình **Hình 3** tính chỉ số Speedup & % Time Saved để phân tích bài toán chi phí đám mây; (4) Tự đánh giá phản biện 4 giới hạn thực tế ở Phần 5.

---

### Nhóm B — Hiểu sâu kỹ thuật trong bài báo Delta Lake

**Câu 3: Tại sao lưu file Parquet trực tiếp trên Amazon S3 lại không có ACID?**
> **Trả lời:** Vì S3 bản chất là kho lưu trữ đối tượng Key-Value, chỉ đảm bảo nguyên tử cho **từng đối tượng đơn lẻ** (ghi 1 file thành công hoặc thất bại), không có cơ chế giao dịch gom nhiều file cùng lúc. Một bảng Spark thường ghi hàng trăm file Parquet: nếu job bị crash giữa chừng thì nửa số file đã ghi nằm lại trên S3 làm bảng bị bẩn (mất Atomicity), và người đọc đồng thời sẽ thấy dữ liệu dở dang (mất Isolation).

**Câu 4: Cơ chế kiểm soát đồng thời lạc quan (OCC) xử lý thế nào khi 2 tiến trình ghi cùng lúc?**
> **Trả lời:** Giả sử bảng đang ở phiên bản `k`. Cả 2 tiến trình A và B đều đọc trạng thái `k`, ghi các file dữ liệu Parquet mới của riêng mình, rồi cùng cố tạo file commit `k+1.json` trong `_delta_log/` bằng thao tác ghi nguyên tử có điều kiện (`put-if-absent`).
> - Tiến trình A tạo `k+1.json` thành công trước.
> - Tiến trình B bị báo file `k+1.json` đã tồn tại -> B đọc lại `k+1.json` của A để kiểm tra xung đột logic:
>   - Nếu A và B ghi vào 2 phân vùng/dữ liệu **không chồng lấn** (ví dụ cùng `APPEND`), B tự động tạo `k+2.json` thành công (Mutual Exclusion).
>   - Nếu có **xung đột thực sự** (cùng sửa/xóa 1 file Parquet), B sẽ hủy giao dịch (rollback) an toàn, báo lỗi xung đột để tránh sai lệch dữ liệu.

**Câu 5: Tại sao cứ 10 commits Delta Lake lại nén thành 1 file Checkpoint Parquet?**
> **Trả lời:** Nếu bảng có 100.000 commits mà mỗi lần truy vấn đều phải đọc lại 100.000 file JSON nhỏ thì độ trễ đọc siêu dữ liệu sẽ cực lớn. Việc nén trạng thái tích lũy (chỉ giữ danh sách file còn hiệu lực, bỏ các file đã `remove`) thành **1 file `.checkpoint.parquet` mỗi 10 commits** giúp tiến trình đọc chỉ cần đọc file checkpoint mới nhất cộng tối đa 9 file JSON lẻ sau đó -> đưa chi phí đọc siêu dữ liệu về mức hằng số **$O(1)$**, và vì Checkpoint cũng là file Parquet nên Spark đọc song song cực nhanh.

**Câu 6: Data Skipping và Z-Ordering khác nhau thế nào? Tại sao cần cả hai?**
> **Trả lời:**
> - **Data Skipping** là cơ chế *lọc bỏ file* dựa trên giá trị `min/max` của 32 cột đầu lưu sẵn trong `_delta_log`. Ví dụ truy vấn `WHERE age = 25`, file nào có `min=30, max=50` sẽ bị bỏ qua ngay mà không cần tải từ S3.
> - Tuy nhiên, nếu dữ liệu bị rải ngẫu nhiên khắp các file thì khoảng `[min, max]` của file nào cũng rộng, Data Skipping sẽ vô tác dụng. Nếu dùng **sắp xếp thường (Global Sort)** theo cột A thì chỉ lọc tốt cột A (99%), còn lọc theo cột B/C/D bị bỏ qua 0%.
> - **Z-Ordering** (dùng đường cong Morton Z-curve) sắp xếp gom cụm **đa chiều đồng thời**, nên khi lọc theo bất kỳ cột nào trong 4 cột (`sourceIP`, `destIP`, `sourcePort`, `destPort`), Data Skipping vẫn bỏ qua đều **44% – 67%** số file.

**Câu 7: Tại sao cùng chạy trên Databricks, Delta Lake (0.93h) lại nhanh hơn cả Parquet thuần (0.99h) dù phải thêm bước quản lý giao dịch?**
> **Trả lời:** Nhờ 2 lý do: (1) Đọc danh sách file từ `_delta_log` nhanh hơn gọi API `LIST` trên S3; và (2) Delta Lake có sẵn thống kê `min/max` trong log để **Data Skipping** loại bỏ các file không liên quan ngay từ bước lập kế hoạch truy vấn, kết hợp với SSD cache nên bù đắp hoàn toàn chi phí ghi/đọc log và thậm chí chạy nhanh hơn 6%.

---

### Nhóm C — Xoáy vào 3 hình vẽ, số liệu & mã nguồn

**Câu 8: Em có chụp ảnh từ bài báo gốc ghép vào không? Em vẽ lại 2 hình bằng công cụ gì?**
> **Trả lời:** Dạ tuyệt đối không ạ. Nhóm tự viết mã nguồn 100% và xuất file vector PDF + PNG 300 DPI:
> - **Hình 1:** Vẽ bằng ngôn ngữ **DOT của Graphviz** kết hợp **Python Pillow** để ghép 2 nhánh (a) và (b).
> - **Hình 2:** Vẽ bằng **Python Matplotlib** (file `ve_hinh2_tpcds.py`), vẽ biểu đồ cột `ax.bar()` kèm hoa văn `hatch` (`'...'`, `'///'`) và chú thích `ax.annotate()`.

**Câu 9: Số liệu trong Hình 2 và Hình 3 em lấy từ đâu? Có ước lượng không?**
> **Trả lời:** 4 con số `0.93h`, `0.99h`, `1.44h`, `3.76h` được trích xuất trực tiếp từ **Mục 6.2 và Figure 6 (trang 11)** của bài báo gốc (chạy TPC-DS 1 TB Power Test trên cụm AWS `1 master + 8 worker i3.2xlarge`). Còn ở Hình 3, nhóm dùng đúng 4 con số gốc này đưa vào 2 công thức toán học chuẩn (`Speedup` và `% Time Saved`) để tính ra `4.04×`, `3.80×`, `2.61×` và `75.3%`, `73.7%`, `61.7%` — hoàn toàn có thể kiểm chứng lại bằng máy tính bỏ túi.

**Câu 10: Hình 3 của em có thực sự "mới" không? Nó bổ sung được giá trị gì so với Figure 6 gốc?**
> **Trả lời:** Dạ có 3 giá trị mới mà Figure 6 gốc không thể hiện trực tiếp:
> 1. **Định lượng ngay hệ số tăng tốc (Speedup):** Figure 6 chỉ vẽ thời gian tuyệt đối (giờ), người đọc phải tự chia `3.76 / 0.93` mới biết nhanh hơn **4.04 lần**. Hình 3 đưa ra luôn trục Speedup kèm đường mốc `1.0×`.
> 2. **Quy đổi sang góc nhìn chi phí Cloud (`% Time Saved`):** Trên AWS, tiền thuê 9 máy `i3.2xlarge` tính theo giờ chạy. Con số **tiết kiệm 75.3% thời gian** ở Panel B giúp lãnh đạo/kỹ sư thấy ngay mức **cắt giảm ~75% chi phí điện toán**.
> 3. **Tách bạch nguồn gốc tối ưu:** Nhìn vào 3 bậc nhảy (`1.00× -> 2.61× -> 3.80× -> 4.04×`), thấy rõ đổi engine từ Presto sang Spark giúp tăng `2.61×`, còn tối ưu runtime + tầng lưu trữ Delta Lake đẩy tiếp lên `4.04×`.

**Câu 11: Tại sao ở Hình 3 em chọn Presto (3.76h) làm mốc chuẩn (Baseline = 1.0×) mà không chọn Spark bên thứ ba?**
> **Trả lời:** Vì trong 4 cấu hình thử nghiệm của bài báo, Presto là hệ thống có thời gian chạy dài nhất (chậm nhất: 3.76h). Chọn phương án chậm nhất làm mốc `1.0×` (0% tiết kiệm) là chuẩn mực phổ biến trong đánh giá hiệu năng hệ thống (Benchmarking), giúp tất cả các hệ thống còn lại đều có Speedup $\ge 1.0\times$ và % Time Saved $\ge 0\%$, biểu đồ trực quan, dễ so sánh và không bị số âm. Tuy nhiên nhóm vẫn chú thích rõ cả tỷ lệ so sánh với Spark bên thứ ba (`1.55×`) trên biểu đồ.

**Câu 12: Nếu thầy yêu cầu mở code Python vẽ Hình 2 hoặc Hình 3 giải thích nhanh?**
> **Trả lời (chỉ vào file `ve_hinh3_dexuat_speedup.py`):** Code gồm 4 bước rõ ràng:
> 1. Khai báo mảng `times = np.array([3.76, 1.44, 0.99, 0.93])` từ Figure 6 gốc.
> 2. Tính `speedup = times[0] / times` và `time_saved = (times[0] - times) / times[0] * 100`.
> 3. Tạo khung 2 biểu đồ song song `fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.5, 6.0))`, vẽ cột, thêm đường chuẩn `axhline(1.0)`, gắn nhãn trực tiếp và mũi tên `annotate`.
> 4. Xuất đồng thời bản ảnh `PNG (dpi=300)` và bản vector `PDF` để chèn vào Word không bị vỡ nét.

---

### Nhóm D — Phản biện, So sánh & Liêm chính học thuật

**Câu 13: Khi nào thì KHÔNG nên dùng Delta Lake?**
> **Trả lời:** Có 3 tình huống không nên dùng Delta Lake (đây cũng là hạn chế nhóm nêu ở Phần 5):
> 1. **Bài toán OLTP / giao dịch tài chính đa bảng phức tạp:** Vì Delta Lake chỉ đảm bảo ACID trong **1 bảng đơn lẻ**, không hỗ trợ transaction xuyên nhiều bảng như PostgreSQL/Oracle.
> 2. **Tải ghi đồng thời cực cao vào cùng 1 phân vùng nóng:** Cơ chế OCC sẽ liên tục bị xung đột commit và phải retry.
> 3. **Streaming độ trễ siêu thấp (dưới mili-giây):** Do phụ thuộc I/O của S3 (50–200ms), các bài toán giao dịch chứng khoán tần suất cao vẫn cần Kafka/Flink in-memory.

**Câu 14: Hiện nay ngoài Delta Lake còn công nghệ nào tương tự? Bài báo này có ý nghĩa gì?**
> **Trả lời:** Hai đối thủ mã nguồn mở lớn cùng phân khúc *Open Table Format* hiện nay là **Apache Iceberg** (Netflix/Apple) và **Apache Hudi** (Uber). Bài báo Delta Lake (VLDB 2020) là một trong những công trình học thuật đầu tiên chuẩn hóa lý thuyết cho mô hình **Data Lakehouse**, chứng minh có thể đạt hiệu năng tương đương Data Warehouse ngay trên Object Storage giá rẻ.

**Câu 15: Nhóm có dùng AI hỗ trợ khi làm bài không? Làm sao đảm bảo tính chính xác?**
> **Trả lời:** Dạ theo đúng quy định môn học, nhóm có dùng AI hỗ trợ rà soát diễn đạt tiếng Việt và viết khung mã nguồn Python Matplotlib/Graphviz để vẽ hình. Tuy nhiên toàn bộ số liệu thực nghiệm (`0.93h`, `3.76h`, `1 triệu partitions`...), công thức tính toán ở Hình 3, và minh chứng Scopus/WoS (`ISSN 2150-8097`, `Scopus ID 21100199855`) đều do nhóm đối chiếu trực tiếp với file bài báo gốc `Delta-Lake-VLDB2020.pdf` và tra cứu thực tế trên Scopus/Clarivate/ScimagoJR, nhóm chịu hoàn toàn trách nhiệm về độ chính xác của bài nộp.

---

## PHẦN 4: CHECKLIST CHUẨN BỊ TRƯỚC KHI VÀO PHÒNG NGÀY MAI

- [ ] Mở sẵn file báo cáo hoàn chỉnh: `Baocao.pdf` (để trình chiếu / chỉ đúng trang 3, 9, 11, 12).
- [ ] Mở sẵn file bài báo gốc: `Delta-Lake-VLDB2020.pdf` (để đối chiếu Figure 1 trang 2 và Figure 6 trang 11 nếu thầy hỏi).
- [ ] Mở sẵn 2 file code Python vẽ hình: `ve_hinh2_tpcds.py` và `ve_hinh3_dexuat_speedup.py` (phòng trường hợp thầy kiểm tra code tự vẽ).
- [ ] Ghi nhớ 5 con số vàng: **`ISSN 2150-8097`** · **`Q1 / CORE A*`** · **`0.93h vs 3.76h`** · **`4.04× / -75.3%`** · **`10 commits -> Checkpoint O(1)`**.
