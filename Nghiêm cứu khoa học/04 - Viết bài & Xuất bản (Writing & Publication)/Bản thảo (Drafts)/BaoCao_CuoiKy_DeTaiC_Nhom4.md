# BÁO CÁO BÀI TẬP CUỐI KỲ

**Cơ sở đào tạo:** Trường Đại học Sài Gòn – Khoa Công nghệ Thông tin  
**Học phần:** Phương pháp Nghiên cứu Khoa học trong Công nghệ Thông tin  
**Tên đề tài:** *Nghiên cứu xây dựng khung tối ưu hóa xuyên tầng và bộ kiểm chứng đầu-cuối cho đường ống dữ liệu học máy trên nền tảng Data Lakehouse mã nguồn mở: Ứng dụng cho bài toán phát hiện gian lận giao dịch tài chính*  
**Lớp:** `DCT123C4`  
**Nhóm sinh viên thực hiện:**
1. Võ Huỳnh Minh Sang — MSSV: `3123411256` (Nhóm trưởng)
2. Nguyễn Đình Cường — MSSV: `3123411043`
3. Châu Quốc Bảo — MSSV: `3123411024`
4. Nguyễn Hoàng Long — MSSV: `3123411179`

**Giảng viên hướng dẫn:** Vũ Ngọc Thanh Sang  
**Thời gian hoàn thiện:** Tháng 12 năm 2026

---

# LỜI MỞ ĐẦU

Trong kỷ nguyên học máy quy mô lớn và điện toán đám mây, hiệu năng cũng như độ tin cậy của một hệ thống trí tuệ nhân tạo không chỉ phụ thuộc vào kiến trúc mô hình mà bị chi phối trực tiếp bởi toàn bộ chuỗi hạ tầng quản trị dữ liệu phía sau — từ định dạng tệp cột trên lưu trữ đối tượng đám mây (*Cloud Object Storage*), tầng bảng giao dịch ACID, động cơ thực thi truy vấn, kho đặc trưng (*Feature Store*) cho đến đường ống nạp dữ liệu trực tuyến vào bộ tăng tốc GPU/TPU. Thực tiễn triển khai cho thấy việc chỉ tối ưu cục bộ một tầng riêng lẻ thường làm điểm nghẽn dịch chuyển sang tầng kế cận thay vì mang lại cải thiện đầu-cuối bền vững.

Xuất phát từ bài toán thực tiễn đó, báo cáo cuối kỳ này không dừng lại ở việc tổng hợp lý thuyết mà tiến hành khảo cứu phản biện năm công trình nền tảng công bố giai đoạn 2020–2023 tại hai diễn đàn hàng đầu thế giới là PVLDB và ACM SIGMOD (đều đạt hạng CORE A\*, Scopus Q1 / Web of Science) gồm *BtrBlocks* (SIGMOD 2023), *Delta Lake* (PVLDB 2020 — bài báo trục từ giai đoạn giữa kỳ), *Photon* (SIGMOD 2022), *FeathrPO* (PVLDB 2023) và *tf.data* (PVLDB 2021) kết hợp rà soát bối cảnh nghiên cứu trong nước để nhận diện bốn khoảng trống kỹ thuật cốt lõi. Từ nền tảng đó, nhóm đề xuất **Khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt** cùng **Cơ chế truyền gợi ý ngữ nghĩa xuyên tầng** và **Giao thức kiểm chứng đầu-cuối 5 bước tăng dần** áp dụng cho bài toán **phát hiện gian lận giao dịch tài chính** (*PaySim* 6,36 triệu dòng và chuẩn *TPCx-AI UC10*), đồng thời cụ thể hóa trọn vẹn **hiện trạng nguyên mẫu đã triển khai, kế hoạch 08 tháng (WP1–WP6), phân công nhân sự, kết quả mong muốn theo 05 tầng, danh mục sản phẩm đầu ra, khả năng ứng dụng thực tiễn, dự trù kinh phí 3.000.000 đồng** và lộ trình phát triển ba giai đoạn hướng tới hạ tầng *AI-Ready Lakehouse*.

---

# CHƯƠNG 1: MỞ ĐẦU, MỤC TIÊU VÀ PHẠM VI NGHIÊN CỨU

## 1.1. Bối cảnh hội tụ giữa Data Lakehouse và Học máy quy mô lớn

Sự bùng nổ của dữ liệu giao dịch thời gian thực cùng chi phí lưu trữ đối tượng đám mây thấp (Amazon S3, Azure ADLS, Google Cloud Storage, MinIO) đã thúc đẩy các tổ chức chuyển dịch từ kiến trúc hai tầng rời rạc (Data Lake cho dữ liệu thô và Data Warehouse đóng kín cho phân tích BI) sang mô hình hợp nhất Data Lakehouse. Kiến trúc này cho phép quản trị tập trung dữ liệu trên định dạng cột mở kèm giao dịch ACID nhằm phục vụ đồng thời truy vấn phân tích SQL lẫn huấn luyện học máy.

Tuy nhiên, khi băng thông mạng đám mây tiệm cận ngưỡng 100 Gbps và bộ tăng tốc phần cứng (GPU/TPU) xử lý đại số tuyến tính nhanh theo cấp số nhân, bài toán cung cấp dữ liệu liên tục, nhất quán và không rò rỉ nhãn thời gian cho vòng đời MLOps đối mặt với sự dịch chuyển liên hoàn của bốn nút thắt kỹ thuật:

1. Nút thắt lưu trữ – bảng ACID: *Delta Lake* (2020) đặt lớp ACID trên tệp Apache Parquet, nhưng Parquet phụ thuộc nén đa dụng nặng (Snappy, Zstd) và nhúng siêu dữ liệu ở đuôi tệp (*footer*), làm bão hòa CPU giải nén trên mạng 100 Gbps.
2. Nút thắt bảng ACID – động cơ tính toán: Khi *Delta Lake* giảm mạnh thao tác I/O nhờ `_delta_log`, *Data Skipping* và *Z-Order*, điểm nghẽn dịch chuyển sang chi phí CPU và bộ thu gom rác (GC) của máy ảo JVM trên Apache Spark.
3. Nút thắt tính toán – kho đặc trưng học máy: Quy trình tạo tập huấn luyện chuỗi thời gian (như phát hiện gian lận thanh toán) phải thực hiện lặp lại phép ghép theo mốc thời gian (*Point-in-Time Join*, yêu cầu $t_{\text{feat}} \le t_{\text{obs}}$ để tránh *Data Leakage*), gây xáo trộn mạng (*shuffle*) lớn và lãng phí tài nguyên.
4. Nút thắt kho đặc trưng – bộ tăng tốc huấn luyện: Khâu đọc, giải mã, xáo trộn và gom lô trên CPU chiếm tới 30% tổng thời gian tính toán cụm sản xuất, khiến GPU/TPU bị nhàn rỗi; đồng thời các lượt dò siêu tham số (*hyperparameter tuning*) đọc và tiền xử lý lặp lại cùng một tập dữ liệu.

## 1.2. Mục tiêu nghiên cứu

Thay vì chỉ dừng ở mô tả tổng quan tài liệu, nghiên cứu xác lập mục tiêu chung và bốn mục tiêu cụ thể có thể kiểm chứng định lượng:

### 1.2.1. Mục tiêu chung
Thiết kế, tích hợp và xây dựng phương pháp đánh giá thực nghiệm cho **khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt** trên nền tảng Data Lakehouse 5 tầng, kết hợp **giao thức kiểm chứng hiệu năng đầu-cuối** ứng dụng cho bài toán **phát hiện gian lận giao dịch tài chính**, nhằm giảm mạnh độ trễ chuẩn bị – nạp dữ liệu huấn luyện, triệt tiêu hoàn toàn hiện tượng rò rỉ dữ liệu thời gian (*Data Leakage*) và hình thành nền tảng tái lập mở phục vụ đào tạo, nghiên cứu và ứng dụng thực tế.

### 1.2.2. Các mục tiêu cụ thể
- **Mục tiêu 1 (MT1 — Thiết kế kiến trúc 5 tầng mở và cơ chế truyền gợi ý ngữ nghĩa xuyên tầng):** Xây dựng kiến trúc tích hợp 100% mã nguồn mở trên nền tảng lưu trữ chuẩn S3 (MinIO) và đề xuất cơ chế truyền gợi ý ngữ nghĩa (*Cross-layer Semantic Hinting*) tự động đồng bộ danh sách cột thực dùng, khóa thực thể và cửa sổ thời gian từ lớp ML/Feature Store xuống cấu hình phân vùng, gom tệp nhỏ, Z-Order của Delta Lake và đọc cắt cột/lọc sớm qua DuckDB + Apache Arrow Zero-copy.
- **Mục tiêu 2 (MT2 — Xây dựng lớp Feature Store chống rò rỉ dữ liệu và đường ống nạp ML tối ưu):** Thiết kế mô-đun *Point-in-Time Join* áp dụng rút gọn *Semijoin*, kiểm tra phân bố phân vị và cơ chế tái sử dụng tập đặc trưng đã vật chất hóa (theo nguyên lý FeathrPO), nối trực tiếp vào đường ống `tf.data` (`AUTOTUNE`, `prefetch`, bộ nhớ đệm chia sẻ liên tác vụ), đảm bảo **0% rò rỉ dữ liệu tương lai** và đặt mục tiêu rút ngắn **40%–60%** tổng thời gian tạo và nạp tập huấn luyện so với đường ống Spark + Parquet tuần tự cơ sở.
- **Mục tiêu 3 (MT3 — Thiết lập Giao thức và Bộ kiểm chứng đầu-cuối 5 bước tăng dần):** Xây dựng quy trình thực nghiệm đối chứng tăng dần (*5-Step Ablation Benchmark*) trên cùng hạ tầng đối với hai tập dữ liệu phát hiện gian lận tài chính (**PaySim** 6,36 triệu giao dịch và **TPCx-AI UC10** ở các mức quy mô SF1–SF10); định lượng đầy đủ thời gian thực thi (Trung vị, P95), thông lượng I/O, CPU/RAM và chất lượng mô hình phân loại (**PR-AUC, ROC-AUC, F1-Score**).
- **Mục tiêu 4 (MT4 — Đánh giá đánh đổi, đóng gói sản phẩm mở và xác lập lộ trình phát triển):** Hệ thống hóa các sự đánh đổi kỹ thuật và điều kiện biên giữa 5 tầng, đóng gói hoàn chỉnh kho mã nguồn mở `OpenML-LakeOpt` tái lập 100%, chuẩn bị công bố ít nhất **01 bài báo khoa học** và đề xuất lộ trình phát triển 03 giai đoạn hướng tới *AI-Ready Lakehouse* (tối ưu chi phí tự động, hỗ trợ dữ liệu đa phương thức/Vector RAG và triển khai phân tán thời gian thực).

## 1.3. Đối tượng, phạm vi và câu hỏi nghiên cứu

- **Đối tượng nghiên cứu:** Chuỗi kiến trúc 5 tầng của hạ tầng cung cấp dữ liệu học máy trên Data Lakehouse đám mây; cơ chế tối ưu hóa tương tác xuyên tầng (`OpenML-LakeOpt`); và giao thức kiểm chứng hiệu năng đầu-cuối trên bài toán phát hiện gian lận giao dịch tài chính.
- **Phạm vi công nghệ và dữ liệu:** Tập trung hoàn toàn vào hệ sinh thái mã nguồn mở tái lập được bằng Docker (MinIO, Apache Parquet, Delta Lake, DuckDB, Apache Arrow, Python Feature Store, TensorFlow `tf.data`, LightGBM/XGBoost/MLP) và dữ liệu bảng chuỗi thời gian giao dịch tài chính (*PaySim* 6,36 triệu bản ghi, *TPCx-AI UC10* SF1–SF10).
- **Phạm vi thời gian và nguồn lực triển khai:** Kế hoạch thực hiện trải dài trong **08 tháng** (*12/2026 – 07/2027*) trên nền tảng hạ tầng container mã nguồn mở (`0` đồng bản quyền phần mềm) với tổng dự trù kinh phí **3.000.000 đồng**, tận dụng máy trạm cá nhân và phòng thực hành Khoa Công nghệ Thông tin – Trường Đại học Sài Gòn.
- **Ba câu hỏi nghiên cứu xuyên suốt:**
  - **RQ1:** Các điểm nghẽn hiệu năng dịch chuyển như thế nào qua năm tầng hạ tầng dữ liệu học máy (từ định dạng tệp cột, bảng ACID, động cơ truy vấn, kho đặc trưng đến đường ống nạp GPU/TPU) và đâu là các khoảng trống khi tích hợp đồng thời cả năm tầng?
  - **RQ2:** Làm thế nào cơ chế truyền gợi ý ngữ nghĩa xuyên tầng kết hợp trao đổi bộ nhớ không sao chép (*Arrow Zero-copy*), tối ưu *Point-in-Time Join* và bộ nhớ đệm chia sẻ trong khung `OpenML-LakeOpt` giải quyết đồng thời bài toán hiệu năng, tính tái lập mở và 0% rò rỉ dữ liệu?
  - **RQ3:** Cần thiết kế giao thức kiểm chứng đầu-cuối như thế nào để cô lập công bằng hiệu quả từng tầng dưới Định luật Amdahl, cân bằng các đánh đổi kỹ thuật và định hướng phát triển hạ tầng sang kỷ nguyên AI/LLM?

## 1.4. Danh mục công trình nền tảng và phân công nhiệm vụ nhóm

Toàn bộ công việc khảo cứu nền tảng, thiết kế phương pháp đề xuất `OpenML-LakeOpt`, tái lập trực quan hóa tối giản và thiết kế giao thức kiểm chứng được phân công rõ cho bốn thành viên lớp `DCT123C4`:

| STT | Tầng kiến trúc | Công trình nền tảng (2020–2023) | Chỉ mục & DOI | Thành viên phụ trách & Vai trò trong đề tài |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Tầng 1: Định dạng tệp cột mở | *BtrBlocks: Efficient Columnar Compression for Data Lakes* — Kuschewski et al., ACM SIGMOD 2023 | CORE A\*, WoS ESCI; DOI: `10.1145/3589263` | Nguyễn Đình Cường (`3123411043`): Khảo cứu Tầng 1, thiết kế tối ưu nén cột/đẩy lọc trên MinIO S3 trong `OpenML-LakeOpt` và lập ma trận đối chiếu. |
| 2 | Tầng 2 (Trục lõi): Bảng giao dịch ACID | *Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores* — Armbrust et al., PVLDB 2020 | CORE A\*, Scopus Q1, WoS; DOI: `10.14778/3415478.3415560` | Võ Huỳnh Minh Sang (`3123411256`, Nhóm trưởng): Điều phối chung, thiết kế kiến trúc `OpenML-LakeOpt` & cơ chế gợi ý ngữ nghĩa (Tầng 2 & Tầng 5), viết Chương 1, 3, 5. |
| 3 | Tầng 3: Thực thi truy vấn vector hóa | *Photon: A Fast Query Engine for Lakehouse Systems* — Behm et al., ACM SIGMOD 2022 (*Best Industry Paper*) | CORE A\*, Scopus, WoS CPCI-S; DOI: `10.1145/3514221.3526054` | Châu Quốc Bảo (`3123411024`): Khảo cứu Tầng 3, thiết kế nhánh mã nguồn mở DuckDB + Apache Arrow Zero-copy và chủ trì Giao thức Kiểm chứng 5 bước tăng dần. |
| 4 | Tầng 4: Kho đặc trưng học máy | *Optimizing Data Pipelines for Machine Learning in Feature Stores* — Liu et al., PVLDB 2023 | CORE A\*, Scopus Q1, WoS; DOI: `10.14778/3625054.3625060` | Nguyễn Hoàng Long (`3123411179`): Khảo cứu Tầng 4, thiết kế mô-đun PIT Join chống rò rỉ dữ liệu cho bài toán gian lận tài chính và chủ trì Chương 4 (Đánh đổi & Lộ trình phát triển). |
| 5 | Tầng 5: Đường ống nạp dữ liệu ML | *tf.data: A Machine Learning Data Processing Framework* — Murray et al., PVLDB 2021 | CORE A\*, Scopus Q1, WoS; DOI: `10.14778/3476311.3476374` | Võ Huỳnh Minh Sang (`3123411256`, Nhóm trưởng): Khảo cứu Tầng 5, thiết kế bộ nhớ đệm chia sẻ liên tác vụ cho `tf.data` và chuẩn hóa hệ thống 14 hình tối giản. |

*Ghi chú liên kết:* Bảng trên tóm tắt phân công theo năm công trình nền tảng ở giai đoạn khảo cứu; kế hoạch triển khai 06 gói công việc (`WP1`–`WP6`), phân công lập trình từng mô-đun và chỉ tiêu kết quả mong muốn theo 05 tầng của khung đề xuất `OpenML-LakeOpt` được trình bày chi tiết tại **Mục 3.5, Mục 3.6 và Mục 3.7**.

---

# CHƯƠNG 2: TỔNG QUAN TÀI LIỆU VÀ XÁC ĐỊNH KHOẢNG TRỐNG NGHIÊN CỨU

Chương 2 tổng quan có chọn lọc năm công trình quốc tế đỉnh cao theo từng tầng kiến trúc kết hợp đánh giá bối cảnh nghiên cứu trong nước, từ đó làm rõ bốn khoảng trống nghiên cứu tạo tiền đề trực tiếp cho phương pháp đề xuất ở Chương 3.

## 2.1. Tầng 1 — Định dạng tệp cột mở và nén nhẹ: BtrBlocks (SIGMOD 2023)

### 2.1.1. Thông tin ấn phẩm và minh chứng chỉ mục
Công trình *"BtrBlocks: Efficient Columnar Compression for Data Lakes"* do bốn tác giả Maximilian Kuschewski, David Sauerwein, Adnan Alhomssi và Viktor Leis (TU Munich và FAU, Đức) công bố tháng 6/2023 trên *Proceedings of the ACM on Management of Data (PACMMOD)*, Tập 1, Số 2, Bài 118, trang `118:1–118:26` (`Online ISSN: 2836-6573`, DOI: `10.1145/3589263`). Ấn phẩm được lập chỉ mục chính thức trong Web of Science Core Collection (ESCI) và kế thừa hạng CORE A\* của hội nghị ACM SIGMOD.

### 2.1.2. Cơ chế kỹ thuật cốt lõi và kết quả thực nghiệm
Trên hạ tầng mạng đám mây 100 Gbps (AWS `c5n.18xlarge`), Apache Parquet bị nghẽn CPU khi giải nén Snappy/Zstd và tốn tới 3 lượt HTTP GET tuần tự cho mỗi cột do nhúng siêu dữ liệu ở đuôi tệp (*footer*). Dựa trên khảo sát Public BI Benchmark (43 bảng, 2.451 cột, 119,5 GB), BtrBlocks đề xuất bốn trụ cột kỹ thuật:
1. Khung nén đệ quy đa tầng (*Cascading Compression*) tối đa 3 tầng chuyên biệt theo kiểu dữ liệu (`Double`, `String`, `Integer`), biến đổi dữ liệu phức tạp về mảng số nguyên để tận dụng `SIMD-FastPFOR`, `SIMD-FastBP128` và `RLE`.
2. Chọn lược đồ bằng lấy mẫu phân tầng 1% (`10 × 64` phần tử trên mỗi khối 64.000 dòng), chỉ tốn 1,2% CPU nhưng đạt tỷ lệ nén sát mức tối ưu lý thuyết (chênh lệch 3,3%).
3. Mã hóa số thực thập phân *Pseudodecimal Encoding* và nén chuỗi *Dict + FSST* hỗ trợ truy cập ngẫu nhiên nhanh.
4. Nguyên tắc tách rời siêu dữ liệu (*Orthogonal Metadata*) loại bỏ footer trong khối nén và giải nén hàng loạt bằng tập lệnh vector AVX2.

Trên 5 tập dữ liệu Public BI đọc từ Amazon S3, BtrBlocks đạt thông lượng nén $T_c = 86,2\text{ Gbps}$ (tiệm cận ngưỡng phần cứng 91 Gbps), băng thông giải nén gốc $T_u = 174,6\text{ GB/s}$ và chi phí `$0,97` cho 10 lượt quét (`10,31` lượt/$) — nhanh hơn 3,48× về $T_c$ (2,22× về $T_u$) so với Parquet+Zstd (`24,8 Gbps`, `5,88` lượt/$), nhanh hơn 2,60× so với Parquet+Snappy (`33,2 Gbps`, `5,75` lượt/$) và rẻ hơn 1,8×–2,6×.

![Hình 2.1: Cây quyết định mã hóa đệ quy của BtrBlocks — Tái tạo từ Figure 3 (SIGMOD 2023)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_1_BtrBlocks_CayNen.png>)

![Hình 2.2: Thông lượng quét S3 và hiệu quả chi phí của BtrBlocks so với Parquet — Tái tạo từ Figure 1 & Table 5 (SIGMOD 2023)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_2_BtrBlocks_S3Scan.png>)

### 2.1.3. Hạn chế và liên hệ với bài toán đề xuất
BtrBlocks chứng minh giá trị của nén nhẹ hướng SIMD và tách rời siêu dữ liệu, nhưng gặp rào cản tương thích hệ sinh thái lớn do Delta Lake/Spark/Python ML mặc định dựa vào Apache Parquet; đồng thời giải nén theo khối 64.000 dòng kém tối ưu cho truy vấn điểm và chưa được kiểm chứng trong đường ống ML hoàn chỉnh.

---

## 2.2. Tầng 2 (Trục lõi) — Tầng bảng giao dịch ACID: Delta Lake (PVLDB 2020)

### 2.2.1. Thông tin ấn phẩm và minh chứng chỉ mục
Bài báo *"Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores"* do nhóm 21 tác giả từ Databricks, UC Berkeley, Stanford và CWI Amsterdam (Michael Armbrust, Tathagata Das, Reynold Xin, Peter Boncz, Ali Ghodsi, Matei Zaharia và cộng sự) công bố tháng 8/2020 trên *PVLDB*, Tập 13, Số 12, trang `3411–3424` (`ISSN: 2150-8097`, DOI: `10.14778/3415478.3415560`). Ấn phẩm thuộc Scopus Q1 (Source ID `21100199855`), Web of Science và đạt hạng CORE A\*.

### 2.2.2. Cơ chế kỹ thuật cốt lõi và kết quả thực nghiệm
Delta Lake khắc phục tình trạng thiếu ACID, hỏng bảng khi ghi lỗi và thao tác liệt kê tệp (`LIST`) chậm của hồ dữ liệu truyền thống bằng ba cơ chế:
1. Nhật ký giao dịch phi máy chủ (`_delta_log`) lưu tuần tự các tệp JSON (`000000.json`, ...) kèm tệp Checkpoint Parquet mỗi 10 giao dịch.
2. Kiểm soát đồng thời lạc quan (*Optimistic Concurrency Control — OCC*) dựa trên thao tác ghi nguyên tử giúp bảo đảm *Snapshot Isolation* và *Serializable*.
3. Tối ưu truy vấn và quản trị vòng đời dữ liệu qua thống kê `min/max` (*Data Skipping*), gom tệp nhỏ (`OPTIMIZE`), phân cụm đa chiều (*Z-Order Clustering*), du hành thời gian (*Time Travel*) phục vụ tái lập tập huấn luyện ML, và mô hình *Medallion* (Bronze → Silver → Gold).

Trên bài đo TPC-DS 1 TB Power Test (AWS `1 Driver + 8 Worker i3.2xlarge`), Delta Lake hoàn thành trong 0,93 giờ — nhanh hơn 1,55× (giảm 35,4% thời gian) so với 3rd-Party Spark Parquet (1,44 giờ) và nhanh hơn 4,04× (giảm 75,3%) so với 3rd-Party Presto (3,76 giờ).

![Hình 2.3: Kiến trúc đường ống Medallion trên tầng bảng ACID Delta Lake — Tái tạo từ Figure 1 (PVLDB 2020)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_3_DeltaLake_Medallion.png>)

![Hình 2.4: Thời gian thực thi TPC-DS 1 TB Power Test — Tái tạo từ Figure 6 (PVLDB 2020)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_4_DeltaLake_TPCDS.png>)

![Hình 2.5: Hệ số tăng tốc và tỷ lệ thời gian cắt giảm của Delta Lake so với Presto (TPC-DS 1 TB)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_5_DeltaLake_Speedup.png>)

### 2.2.3. Hạn chế và liên hệ với bài toán đề xuất
Delta Lake đặt nền móng vững chắc cho quản trị bảng ACID và *Time Travel*, nhưng vẫn lệ thuộc vào tệp Parquet cũ, chịu xung đột OCC khi nhiều luồng ghi nhỏ diễn ra đồng thời, và chưa tự động căn chỉnh khóa phân vùng/Z-Order theo nhu cầu truy xuất của đường ống học máy phía trên.

---

## 2.3. Tầng 3 — Động cơ thực thi truy vấn vector hóa: Photon (SIGMOD 2022)

### 2.3.1. Thông tin ấn phẩm và minh chứng chỉ mục
Bài báo *"Photon: A Fast Query Engine for Lakehouse Systems"* do 24 tác giả thuộc Databricks (Alexander Behm, Shoumik Palkar, Reynold Xin, Matei Zaharia và cộng sự) công bố tại *ACM SIGMOD '22* (trang `2326–2339`, DOI: `10.1145/3514221.3526054`), đạt giải *SIGMOD 2022 Industry Best Paper Award*. Hội nghị đạt hạng CORE A\*, lập chỉ mục trong Scopus và Web of Science CPCI-S.

### 2.3.2. Cơ chế kỹ thuật cốt lõi và kết quả thực nghiệm
Khi I/O được Delta Lake cắt giảm mạnh, nút thắt dịch chuyển sang chi phí CPU và thu gom rác (GC) của máy ảo JVM trên Spark SQL. Photon xây dựng nhân thực thi vector hóa viết thuần bằng C++ (SIMD) nhúng trong Executor của Databricks Runtime với bốn kỹ thuật chính:
1. Thông dịch vector hóa theo lô cột (`Column Batch + Position List`) dùng C++ template biên dịch để loại bỏ rẽ nhánh và tận dụng SIMD.
2. Bảng băm vector hóa ba pha tách riêng băm theo lô, nạp con trỏ song song và so sánh khóa.
3. Thích nghi vi mô cấp batch ở thời điểm chạy (*Adaptive Join Compaction*, cờ *all-ASCII SIMD*, *Adaptive Shuffle Encoding*).
4. Triển khai từng phần (*Partial Rollout*) truyền con trỏ `OffHeapColumnVector` qua Zero-copy JNI chỉ tốn 23 ns (0,06% tổng thời gian).

Trên TPC-H SF=3000, Photon đạt tăng tốc trung bình 4,0× (đỉnh 23× ở Q1) và lập kỷ lục kiểm toán TPC-DS 100 TB. Trên truy vấn TPC-DS Q24 (cụm 16 nút), bật *Adaptive Join Compaction* cắt giảm thời gian từ 120 giây (không nén) xuống 76 giây — nhanh hơn 1,55× so với DBR (118 giây).

![Hình 2.6: Kiến trúc động cơ vector hóa Photon tích hợp trong Databricks Runtime — Tái tạo từ Figure 1 (SIGMOD 2022)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_6_Photon_Arch.png>)

![Hình 2.7: Hiệu quả Adaptive Join Compaction trên TPC-DS Q24 — Tái tạo từ Figure 9 (SIGMOD 2022)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_7_Photon_Q24.png>)

### 2.3.3. Hạn chế và liên hệ với bài toán đề xuất
Hạn chế lớn nhất của Photon là mã nguồn đóng thương mại độc quyền trên Databricks, khiến cộng đồng học thuật và sinh viên không thể tái lập độc lập; đồng thời động cơ phải chuyển về JVM chậm khi gặp UDF Python ML. Trong khung đề xuất `OpenML-LakeOpt` (Chương 3), nhóm thay thế vai trò thực thi vector hóa C++/SIMD này bằng động cơ mã nguồn mở **DuckDB** kết hợp chuẩn trao đổi bộ nhớ không sao chép **Apache Arrow**.

---

## 2.4. Tầng 4 — Kho đặc trưng học máy: FeathrPO (PVLDB 2023)

### 2.4.1. Thông tin ấn phẩm và minh chứng chỉ mục
Công trình *"Optimizing Data Pipelines for Machine Learning in Feature Stores"* do nhóm 10 tác giả tại Microsoft Gray Systems Lab (Rui Liu, Kwanghyun Park, Fotis Psallidas, Jesús Camacho-Rodríguez và cộng sự) công bố tháng 8/2023 trên *PVLDB*, Tập 16, Số 13, trang `4230–4239` (DOI: `10.14778/3625054.3625060`), thuộc Scopus Q1, Web of Science và CORE A\*.

### 2.4.2. Cơ chế kỹ thuật cốt lõi và kết quả thực nghiệm
Phép toán đắt đỏ và dễ gây sai lệch nhất trong MLOps là ghép theo mốc thời gian *Point-in-Time (PIT) Join*, yêu cầu mỗi nhãn ở thời điểm $t_{\text{obs}}$ chỉ được ghép với đặc trưng mới nhất tại $t_{\text{feat}} \le t_{\text{obs}}$ để phòng tránh tuyệt đối lỗi rò rỉ dữ liệu (*Data Leakage*). FeathrPO bổ sung lớp tối ưu không xâm lấn vào Feature Store Feathr gồm ba trụ cột:
1. Mô hình chi phí nhận biết bố cục dùng *KLL Sketches* (độ chính xác ước lượng 96,84%–99,73%, vượt Spark 89,61%–92,19%) giúp tránh suy thoái khi độ chọn lọc cao.
2. Tái sử dụng tính toán (*Matcher/Rewriter*) chỉ tính phần chênh lệch (*delta*) kết hợp rút gọn *Semijoin* theo khoảng `[min_ts, max_ts]` để cắt giảm *shuffle*.
3. Chọn bố cục phân vùng thời gian tự động bằng Quy hoạch Nguyên Nhị phân (BIP, giải bằng Google OR-Tools trong 6–7 giây).

Trên 4 tập dữ liệu (`TPCx-AI UC7`, `TPCx-AI UC10`, `Kaggle-Favorita`, `Kaggle-eCommerce`), FeathrPO đạt tăng tốc lên tới 3,00× ở bài toán phát hiện gian lận tài chính `TPCx-AI UC10` (và 2,50× với thuật toán *Union Merge*), duy trì 1,3×–2,3× khi mở rộng quy mô từ SF1 đến SF100.

![Hình 2.8: Kiến trúc tích hợp các mô-đun tối ưu của FeathrPO trong Feathr — Tái tạo từ Figure 8 (PVLDB 2023)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_8_FeathrPO_Arch.png>)

![Hình 2.9: Hệ số cải thiện hiệu năng PIT Join của FeathrPO trên 4 tập dữ liệu — Tái tạo từ Figure 12 (PVLDB 2023)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_9_FeathrPO_Speedup.png>)

### 2.4.3. Hạn chế và liên hệ với bài toán đề xuất
FeathrPO mới tối ưu ở tầng kế hoạch logic trên Spark JVM nên chưa khai thác được tốc độ thực thi vector hóa C++ và trao đổi không sao chép Arrow; đồng thời việc chỉ định vật chất hóa bảng đặc trưng còn mang tính thủ công và chưa liên thông trực tiếp với đường ống nạp dữ liệu huấn luyện `tf.data`.

---

## 2.5. Tầng 5 — Đường ống nạp dữ liệu huấn luyện ML: tf.data (PVLDB 2021)

### 2.5.1. Thông tin ấn phẩm và minh chứng chỉ mục
Bài báo *"tf.data: A Machine Learning Data Processing Framework"* do bốn tác giả Derek G. Murray, Jiří Šimša, Ana Klimovic và Ihor Indyk (Google) công bố tháng 8/2021 trên *PVLDB*, Tập 14, Số 12, trang `2945–2958` (DOI: `10.14778/3476311.3476374`), thuộc Scopus Q1, Web of Science và CORE A\*.

### 2.5.2. Cơ chế kỹ thuật cốt lõi và kết quả thực nghiệm
Khảo sát hàng triệu tác vụ huấn luyện thực tế tại Google cho thấy 30% tổng thời gian tính toán tiêu tốn ở đường ống đầu vào (*input pipeline*) và 75% tác vụ có dung lượng đầu ra sau tiền xử lý nhỏ hơn dữ liệu thô đọc qua mạng. Hệ thống `tf.data` giải quyết bằng ba lớp tối ưu:
1. Song song hóa phần mềm (`interleave`, `map(num_parallel_calls)`, `prefetch`) kết hợp đọc phi tất định giảm tắc nghẽn đầu hàng.
2. Tối ưu đồ thị tĩnh Grappler gộp toán tử (`map + batch`, `map + map`, `map + filter`) và vector hóa phép biến đổi.
3. Tối ưu động `AUTOTUNE` duyệt hai chiều cây Iterator, mô hình hóa toán tử bất đồng bộ bằng hàng đợi M/M/1/k ($p_{\text{empty}}$) và giải bằng Gradient Descent để tự động điều chỉnh mức song song và kích thước bộ đệm.

Trên bộ chuẩn MLPerf (`8×TPUv3`), `tf.data` rút ngắn thời gian hội tụ đầu-cuối trung bình 7,0× và đạt đỉnh 21,0× (ResNet-50), 22,0× (SSD), trong đó `AUTOTUNE` bám sát cấu hình chuyên gia chỉnh tay trong phạm vi dưới 1% ở 4/5 bài chuẩn.

![Hình 2.10: Mô hình duyệt hai chiều ước lượng độ trễ của AUTOTUNE — Tái tạo từ Figure 5 (PVLDB 2021)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_10_tfdata_Autotune.png>)

![Hình 2.11: Hệ số tăng tốc huấn luyện đầu-cuối của tf.data trên bộ chuẩn MLPerf — Tái tạo từ Figure 8 (PVLDB 2021)](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_11_tfdata_MLPerf.png>)

### 2.5.3. Hạn chế và liên hệ với bài toán đề xuất
Chính số liệu sản xuất tại Google cho thấy hai giới hạn lớn của `tf.data`: chưa tự động đẩy phép chiếu/lọc (*projection/filter pushdown*) xuống tầng lưu trữ Lakehouse nên vẫn truyền tải nhiều cột thừa qua mạng, và chưa tích hợp sẵn cơ chế chia sẻ bộ nhớ đệm liên tác vụ khi chạy lặp lại nhiều lượt dò siêu tham số.

---

## 2.6. Tình hình nghiên cứu trong nước và tổng hợp 04 khoảng trống nghiên cứu

Tại Việt Nam, cùng với tốc độ phát triển mạnh của thanh toán điện tử và ngân hàng số, bài toán xử lý dữ liệu giao dịch quy mô lớn để phát hiện gian lận ngày càng cấp thiết. Tuy nhiên, các nghiên cứu học thuật trong nước (tại các hội nghị FAIR, RIVF, NICS) và thực tiễn triển khai vẫn phân tách thành hai nhánh rời rạc: nhánh mô hình học máy chủ yếu huấn luyện trên tệp CSV tĩnh dung lượng nhỏ (dễ gặp rò rỉ dữ liệu thời gian), trong khi nhánh hạ tầng Big Data mới dừng ở thu thập – lưu trữ phục vụ báo cáo BI mà thiếu lớp Feature Store chống rò rỉ dữ liệu và tối ưu đường ống ML.

Tổng hợp cả trong và ngoài nước, bốn khoảng trống nghiên cứu cốt lõi được xác lập:
1. **Thiếu cơ chế truyền gợi ý ngữ nghĩa xuyên tầng:** Cả năm công trình mới tối ưu cục bộ trong từng tầng; tầng ML chưa truyền ngược tập cột dùng và cửa sổ thời gian xuống Delta Lake và tầng tệp cột.
2. **Rào cản mã nguồn đóng và chi phí sao chép bộ nhớ C++ ↔ Python:** Photon là sản phẩm đóng của Databricks, BtrBlocks chưa tương thích sẵn với Delta Lake, và giao tiếp Spark JVM ↔ Python ML vẫn tốn chi phí tuần tự hóa lớn.
3. **Tính toán trùng lặp giữa các lượt dò siêu tham số:** Thiếu cơ chế kết hợp tái sử dụng *Point-in-Time Join* với bộ nhớ đệm chia sẻ liên tác vụ ở tầng `tf.data`.
4. **Thiếu giao thức kiểm chứng đầu-cuối thống nhất:** Năm công trình đo trên năm bộ chuẩn và mốc `1,0×` rời rạc, không thể cộng/nhân hệ số tăng tốc theo Định luật Amdahl.

---

# CHƯƠNG 3: ĐỀ XUẤT MỚI — KHUNG `OpenML-LakeOpt`, KẾ HOẠCH TRIỂN KHAI, KẾT QUẢ MONG MUỐN VÀ DỰ TRÙ KINH PHÍ

Chương 3 giải đáp trực tiếp câu hỏi nghiên cứu RQ2 và chuyển hóa toàn bộ ý tưởng đề xuất thành một **kế hoạch nghiên cứu – triển khai hoàn chỉnh có tính khả thi cao**: từ thiết kế kiến trúc 100% mã nguồn mở `OpenML-LakeOpt`, cơ chế truyền gợi ý ngữ nghĩa xuyên tầng, giao thức kiểm chứng đầu-cuối 5 bước tăng dần, đến **hiện trạng nguyên mẫu đã xây dựng, tiến độ 08 tháng (WP1–WP6), phân công chi tiết cho 04 thành viên, kết quả mong muốn theo từng tầng, danh mục sản phẩm – khả năng ứng dụng thực tiễn và dự trù kinh phí thực hiện**.

## 3.1. Kiến trúc 5 tầng mã nguồn mở `OpenML-LakeOpt`

Để khắc phục rào cản mã nguồn đóng (Photon) và tính rời rạc giữa năm công trình gốc, nhóm đề xuất **Khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt** (Hình 3.1), đóng gói hoàn toàn trên Docker để tái lập được trên máy tính phòng thí nghiệm lẫn hạ tầng doanh nghiệp vừa và nhỏ:

![Hình 3.1: Kiến trúc khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_1_OpenML_LakeOpt_Arch.png>)

Sự ánh xạ có chủ đích từ năm công trình lý thuyết sang bản hiện thực mã nguồn mở khả thi gồm:
- **Hạ tầng lưu trữ đối tượng:** Sử dụng **MinIO** (tương thích hoàn toàn giao thức Amazon S3 `s3a://`) lưu trữ dữ liệu bảng tài chính *PaySim* (6,36 triệu dòng) và *TPCx-AI UC10*.
- **Tầng 1 (Định dạng tệp cột mở):** Áp dụng Apache Parquet cấu hình nén tối ưu (`Zstd`/`Snappy` kết hợp *Dictionary* và *RLE* theo kiểu cột) cùng đẩy phép chiếu/lọc sớm (*Projection & Predicate Pushdown*), kế thừa nguyên lý tối ưu tốc độ giải nén và giảm byte đọc S3 của *BtrBlocks*.
- **Tầng 2 (Bảng giao dịch ACID):** Sử dụng **Delta Lake** mã nguồn mở (`_delta_log`, phân vùng theo ngày/loại giao dịch, lệnh `OPTIMIZE` gom tệp nhỏ, phân cụm **Z-Order** theo khóa tài khoản và *Time Travel* khóa phiên bản dữ liệu huấn luyện).
- **Tầng 3 (Động cơ thực thi vector hóa):** Thay thế vai trò thương mại đóng của *Photon* bằng động cơ phân tích vector hóa C++/SIMD mã nguồn mở **DuckDB** [15], đọc trực tiếp siêu dữ liệu Delta Lake và xuất kết quả sang Python qua chuẩn bộ nhớ cột không sao chép **Apache Arrow Zero-copy**, triệt tiêu hoàn toàn chi phí JVM/GC và chi phí tuần tự hóa.
- **Tầng 4 (Lớp Feature Store chống rò rỉ dữ liệu):** Hiện thực mô-đun Python/SQL thực thi phép ghép *Point-in-Time Join* đa bảng áp dụng ba nguyên lý cốt lõi của *FeathrPO*: rút gọn *Semijoin* theo khoảng `[min_ts, max_ts]`, kiểm tra phân bố phân vị thời gian và tái sử dụng bảng đặc trưng đã vật chất hóa theo phần chênh lệch (*delta*).
- **Tầng 5 (Đường ống nạp huấn luyện ML):** Tích hợp **TensorFlow tf.data** bật `interleave`, `map` song song, `prefetch`, `AUTOTUNE` bổ sung **bộ nhớ đệm chia sẻ liên tác vụ (Cross-job Shared Cache)** cấp lát cắt đặc trưng cho các vòng dò siêu tham số mô hình phát hiện gian lận (*LightGBM, XGBoost, MLP*).

## 3.2. Phương pháp mới cốt lõi: Cơ chế truyền gợi ý ngữ nghĩa xuyên tầng

Điểm mới trung tâm của `OpenML-LakeOpt` là **Cơ chế truyền gợi ý ngữ nghĩa xuyên tầng (Cross-layer Semantic Hinting)** giúp phá vỡ ranh giới tối ưu cục bộ giữa tầng ML và tầng lưu trữ Lakehouse qua quy trình bốn bước khép kín:

1. **Bước 1 — Trích xuất đặc tả ngữ nghĩa từ tác vụ ML (Tầng 5 & Tầng 4):** Trước khi thực thi đường ống, bộ phân tích đặc tả đọc cấu hình đặc trưng của bài toán phát hiện gian lận tài chính để trích xuất bộ tứ gợi ý ngữ nghĩa $\mathcal{H} = (\mathcal{C}_{\text{used}}, k_{\text{entity}}, [t_{\min}, t_{\max}], W_{\text{agg}})$, trong đó $\mathcal{C}_{\text{used}}$ là tập cột thực sự đưa vào mô hình, $k_{\text{entity}}$ là khóa định danh tài khoản nguồn/đích, $[t_{\min}, t_{\max}]$ là khoảng thời gian huấn luyện và $W_{\text{agg}}$ là các cửa sổ trượt đặc trưng (1 giờ, 24 giờ, 7 ngày).
2. **Bước 2 — Căn chỉnh bố cục vật lý và cắt giảm I/O (Truyền xuống Tầng 2 & Tầng 1):** Bộ điều phối truyền ngược $\mathcal{H}$ xuống tầng Delta Lake để tự động cấu hình khóa phân vùng thời gian (`tx_date`), khóa phân cụm **Z-Order** theo `(k_entity, timestamp)` và thiết lập bộ lọc cắt cột/lọc hàng ngay tại lớp quét Parquet trên MinIO. Cơ chế này trực tiếp giải quyết thực trạng 75% tác vụ ML đọc thừa dữ liệu được ghi nhận trong nghiên cứu *tf.data* [5].
3. **Bước 3 — Ghép đặc trưng Point-in-Time Join không rò rỉ dữ liệu qua Arrow Zero-copy (Tầng 3 & Tầng 4):** Động cơ vector hóa DuckDB nạp trực tiếp lát cắt dữ liệu tối giản từ Delta Lake, áp dụng rút gọn *Semijoin* theo khoảng thời gian mở rộng $[t_{\min} - \max(W_{\text{agg}}), t_{\max}]$, kiểm tra khóa băm bảng đặc trưng đã vật chất hóa để tái sử dụng phần trùng lặp, rồi thực hiện *ASOF JOIN* thỏa mãn nghiêm ngặt điều kiện nhân quả $t_{\text{feat}} \le t_{\text{obs}}$ (kèm bộ kiểm thử đơn vị xác minh **0% Data Leakage**). Bảng kết quả được bàn giao sang Python dưới dạng *Arrow Table* không sao chép bộ nhớ.
4. **Bước 4 — Nạp huấn luyện song song và chia sẻ bộ nhớ đệm liên tác vụ (Tầng 5):** Đường ống `tf.data` tiếp nhận trực tiếp mảng tensor từ Arrow, kích hoạt `AUTOTUNE` tự cân bằng luồng CPU/bộ đệm, đồng thời lưu chữ ký băm $(\text{delta\_version}, \mathcal{H})$ của tập đặc trưng sạch vào vùng nhớ đệm chia sẻ. Khi thực hiện 10–20 lượt dò siêu tham số cho LightGBM, XGBoost hoặc MLP trên cùng lát cắt, các lượt chạy kế tiếp tái sử dụng trực tiếp tập đã tiền xử lý thay vì lặp lại toàn bộ truy vấn S3 và phép PIT Join.

## 3.3. Thiết kế Giao thức Kiểm chứng Đầu-Cuối 5 bước tăng dần

Nhằm giải quyết khoảng trống thiếu chuẩn đánh giá đầu-cuối (RQ3), nhóm thiết kế **Giao thức Kiểm chứng Đầu-Cuối 5 Bước Tăng dần (5-Step Ablation Benchmark)** thực thi trên cùng một hạ tầng Docker cố định và hai tập dữ liệu phát hiện gian lận tài chính thực tế:
- **Tập dữ liệu 1 — PaySim Synthetic Financial Dataset [16]:** `6.362.620` giao dịch thanh toán di động (`~493 MB`), `743` bước thời gian (30 ngày), tỷ lệ nhãn gian lận `0,129%` (mất cân bằng nghiêm trọng). Nhóm bổ sung bảng đặc trưng lịch sử tài khoản theo cửa sổ trượt (1h, 24h, 7d) để tạo bài toán *Point-in-Time Join* đa bảng thực tế.
- **Tập dữ liệu 2 — TPCx-AI Use Case 10 [16]:** Sinh chuẩn ở các mức quy mô tăng dần (`SF1`, `SF3`, `SF10`) để đánh giá khả năng mở rộng (*scalability*).
- **Quy tắc chia tập chống rò rỉ:** Phân chia nghiêm ngặt theo trục thời gian (*Temporal Split*: `70%` Huấn luyện – `15%` Kiểm định – `15%` Kiểm thử).

![Hình 3.2: Giao thức kiểm chứng đầu-cuối 5 bước tăng dần trên PaySim và TPCx-AI UC10](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_2_Ablation_Protocol.png>)

Sáu cấu hình đối chứng tăng dần được thiết kế như bảng dưới đây:

| Cấu hình | Thành phần kích hoạt tăng dần | Mục tiêu đo đạc / Giả thuyết kiểm chứng |
| :-: | :--- | :--- |
| **B0** *(Cơ sở)* | Spark + tệp CSV/Parquet cơ sở, PIT Join trực tiếp không lọc, nạp dữ liệu Python tuần tự | Thiết lập mốc hiệu năng nền (`1,0×`) cho đường ống ML chưa tối ưu. |
| **S1** *(+ Tầng 1)* | Tối ưu nén cột Parquet (Zstd/Snappy/Dict/RLE) + đẩy phép chiếu & lọc sớm theo $\mathcal{C}_{\text{used}}$ | Định lượng mức giảm dung lượng lưu trữ và lưu lượng byte đọc từ MinIO S3. |
| **S2** *(+ Tầng 2)* | Chuyển sang bảng Delta Lake (`_delta_log`, phân vùng thời gian, `OPTIMIZE`, Z-Order theo $k_{\text{entity}}$) | Đo tỷ lệ tệp bỏ qua (*Data Skipping*), tốc độ lọc lát cắt và tính ACID/Time Travel. |
| **S3** *(+ Tầng 3)* | Bật động cơ vector hóa C++/SIMD DuckDB đọc Delta Lake + xuất Apache Arrow Zero-copy | Đo mức cắt giảm chi phí CPU/JVM và chi phí chuyển đổi dữ liệu sang Python ML. |
| **S4** *(+ Tầng 4)* | Bật lớp Feature Store PIT Join tối ưu (*Semijoin*, tái sử dụng đặc trưng delta, kiểm thử 0% leakage) | Đo mức giảm thời gian phép ghép chuỗi thời gian và lượng *shuffle*. |
| **S5** *(+ Tầng 5)* | Bật trọn vẹn `tf.data` (`interleave`, `map`, `prefetch`, `AUTOTUNE`) + bộ nhớ đệm chia sẻ liên tác vụ | Đo thông lượng nạp mẫu, thời gian hoàn tất 10 lượt dò siêu tham số và độ chính xác mô hình. |

Mỗi cấu hình chạy lặp tối thiểu **05 lần độc lập**, tách bạch hoàn toàn **Cold Cache** và **Warm Cache**; báo cáo **Trung vị (Median)**, **Phân vị P95**, kiểm định thống kê phi tham số (*Mann-Whitney U / Wilcoxon*, $\alpha = 0,05$), đồng thời đối chiếu chất lượng mô hình phát hiện gian lận bằng **PR-AUC**, **ROC-AUC** và **F1-Score** để khẳng định tối ưu hạ tầng giữ nguyên tính đúng đắn dự báo.

## 3.4. Ma trận đối chiếu năm công trình nền tảng và tổng hợp định lượng cơ sở

Bảng dưới đây đối chiếu toàn diện năm công trình nền tảng làm cơ sở lý thuyết cho `OpenML-LakeOpt`, tiếp theo là biểu đồ tổng hợp hiệu quả cải thiện riêng từng tầng (Hình 3.3).

| Tiêu chí so sánh | Tầng 1: BtrBlocks (SIGMOD 2023) | Tầng 2: Delta Lake (PVLDB 2020) | Tầng 3: Photon (SIGMOD 2022) | Tầng 4: FeathrPO (PVLDB 2023) | Tầng 5: tf.data (PVLDB 2021) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Ấn phẩm & Xếp hạng | ACM SIGMOD 2023 (*PACMMOD*), WoS ESCI, CORE A\* | PVLDB 2020, Scopus Q1, WoS, CORE A\* | ACM SIGMOD 2022 (*Best Industry Paper*), Scopus, WoS, CORE A\* | PVLDB 2023, Scopus Q1, WoS, CORE A\* | PVLDB 2021, Scopus Q1, WoS, CORE A\* |
| Nút thắt giải quyết | Parquet giải nén chậm trên mạng 100 Gbps | Object Store thiếu ACID, tệp nhỏ, LIST chậm | Chi phí CPU/JVM và GC của Spark SQL | PIT Join chậm, shuffle lớn, tính lặp đặc trưng | Nghẽn CPU tiền xử lý làm GPU/TPU nhàn rỗi |
| Kỹ thuật cốt lõi | Nén đệ quy ≤ 3 tầng, lấy mẫu 1%, *Pseudodecimal*, *FSST*, SIMD AVX2 | `_delta_log`, OCC, *Data Skipping*, *Z-Order*, *Time Travel*, Medallion | C++ vector hóa SIMD, *Adaptive Join Compaction*, Zero-copy JNI | *KLL sketches*, tái sử dụng delta, *Semijoin*, chọn phân vùng BIP | API `Dataset`/`Iterator`, Grappler *fusion*, động `AUTOTUNE` (M/M/1/k) |
| Kết quả định lượng | $T_c = 86,2\text{ Gbps}$ (2,6×–3,5× Parquet), rẻ hơn 1,8× | Nhanh 1,55× Spark Parquet, 4,04× Presto (TPC-DS 1 TB) | TB 4,0× TPC-H (đỉnh 23× Q1); kỷ lục TPC-DS 100 TB; 1,55× Q24 | Tăng tốc 1,4×–3,00× (`TPCx-AI UC10`); KLL đạt 99,7% | Tăng tốc hội tụ 7,0× TB (đỉnh 21×–22×); `AUTOTUNE` ≤ 1% |
| Ánh xạ vào `OpenML-LakeOpt` | Parquet nén nhẹ + đẩy phép chiếu/lọc sớm trên MinIO S3 | Tầng bảng lõi Delta Lake + căn chỉnh Z-Order theo gợi ý ML | Thay thế mở bằng **DuckDB (C++/SIMD) + Apache Arrow Zero-copy** | Mô-đun PIT Join *Semijoin* + tái sử dụng đặc trưng 0% leakage | `tf.data` (`AUTOTUNE`) + bộ nhớ đệm chia sẻ liên tác vụ |

![Hình 3.3: Tổng hợp định lượng hiệu quả cải thiện từ 05 công trình nền tảng trên các mốc đối chứng riêng](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_3_TongHop_5Tang.png>)

*Lưu ý phương pháp luận:* Tuyệt đối không cộng hoặc nhân trực tiếp các hệ số tăng tốc giữa năm công trình ở Hình 3.3 để suy diễn tốc độ đầu-cuối, vì mỗi công trình sử dụng bộ dữ liệu, hạ tầng và mốc `1,0×` khác nhau, đồng thời bị ràng buộc bởi Định luật Amdahl. Chính vì vậy, Giao thức kiểm chứng 5 bước tăng dần (Mục 3.3) là bước bắt buộc để định lượng khách quan hiệu quả tích lũy thực tế.

## 3.5. Hiện trạng nguyên mẫu đã triển khai và kế hoạch thực hiện (08 tháng)

Để bảo đảm đề xuất `OpenML-LakeOpt` không dừng ở thiết kế lý thuyết mà gắn chặt với năng lực triển khai thực tế, nhóm xây dựng kế hoạch thực hiện như một dự án nghiên cứu đang vận hành xuyên suốt **08 tháng** (*từ tháng 12/2026 đến tháng 07/2027*, quy mô đề tài nghiên cứu khoa học sinh viên cấp Trường Loại C), kế thừa trực tiếp hạ tầng nguyên mẫu đã kiểm chứng ở giai đoạn tiền đề.

### 3.5.1. Hiện trạng nền tảng đã xây dựng và kiểm chứng (Giai đoạn Tiền đề — Hoàn thành 100%)

Trước khi bước vào chu kỳ mở rộng trọn vẹn 05 tầng, nhóm đã thiết kế, cài đặt và kiểm chứng thực tế trên máy thật **nguyên mẫu đường ống tiếp nhận – lưu trữ (*Ingestion → Storage*)** cho dữ liệu giao dịch tài chính *PaySim* bằng bộ công nghệ mã nguồn mở đóng gói trên Docker Compose (**Apache Kafka KRaft, PySpark Structured Streaming / Micro-batch, MinIO chuẩn S3, Apache Parquet Snappy và DuckDB SQL**), đạt các kết quả đo đạc nền đã được xác nhận bằng tệp nhật ký kiểm chứng:
- **Thông lượng tiếp nhận và chất lượng dữ liệu (Veracity):** Đường ống thu thập từ Kafka, lọc bản ghi lỗi sang vùng cách ly (*Quarantine/DLQ*) và khử trùng lặp theo `transaction_id` đạt thông lượng đỉnh **300.395 bản ghi/giây** ở kích thước vi lô `10.000` giao dịch (độ trễ vi lô `33,29 ms`), bảo đảm độ chính xác khử trùng lặp và phân loại lỗi **100%** (`10.000` bản ghi hợp lệ, `500` bản ghi trùng lặp và `500` bản ghi lỗi được cách ly hoàn toàn trên tập thử `11.000` dòng).
- **Hiệu quả nén cột trên Object Storage (Tầng 1 tiền đề):** Trên tập thử nghiệm `100.000` giao dịch, định dạng **Parquet (Snappy)** giảm **81,0%** dung lượng lưu trữ so với JSON Lines (`34,93 MB` xuống `6,63 MB`) và giảm **52,3%** so với CSV (`13,90 MB` xuống `6,63 MB`).
- **Gộp tệp nhỏ (Small Files Compaction) và cắt vùng phân hoạch (Partition Pruning):** Kịch bản gộp tệp kiểm chứng trực tiếp trên MinIO giúp cắt giảm **80%** số lượng tệp (`45` tệp xuống `9` tệp trên `9` phân vùng `tx_date/tx_type`), giữ nguyên **100%** hàm băm toàn vẹn dữ liệu (`SHA-256`) và tổng tiền giao dịch; đồng thời truy vấn đối soát qua **DuckDB** khi bật cắt vùng phân hoạch nhanh hơn **1,9×** (`6,33 ms` giảm xuống `3,33 ms`).
- **Cơ sở học thuật và công cụ trực quan hóa:** Nhóm đã hoàn tất phân tích 05 bài báo lõi (đạt 10/10 giai đoạn giữa kỳ với *Delta Lake*), chuẩn hóa bộ 14 biểu đồ lập trình bằng Python (`matplotlib`, 300 DPI) và hoàn thiện bản đặc tả kiến trúc `OpenML-LakeOpt`.

Kết quả giai đoạn tiền đề khẳng định hạ tầng container MinIO, Parquet và DuckDB đã vận hành ổn định, cho phép nhóm tập trung toàn bộ chu kỳ 08 tháng kế tiếp vào các hạng mục lõi mới: nâng cấp tầng bảng **Delta Lake ACID + Z-Order**, xây dựng **cơ chế truyền gợi ý ngữ nghĩa xuyên tầng**, cài đặt **Feature Store Point-in-Time Join 0% Data Leakage**, tích hợp **tf.data + bộ nhớ đệm chia sẻ** và chạy trọn vẹn **bộ kiểm chứng 5 bước tăng dần**.

### 3.5.2. Kế hoạch triển khai 06 gói công việc (WP1–WP6) theo tiến độ 08 tháng

| Gói việc | Nội dung triển khai chủ yếu *(Gắn với mục tiêu MT1–MT4)* | Thời gian thực hiện | Trạng thái | Cột mốc kiểm tra (Milestone) |
| :-: | :--- | :---: | :---: | :--- |
| **WP1** | Hoàn thiện tổng quan trong/ngoài nước; chốt đặc tả kiến trúc 5 tầng `OpenML-LakeOpt`, cấu trúc bộ tứ gợi ý ngữ nghĩa $\mathcal{H}$ và lược đồ Medallion (Bronze → Silver → Gold) trên MinIO S3 *(MT1)*. | 12/2026 – 01/2027 *(Tháng 1–2)* | Đang thực hiện (~70%) | Bản đặc tả kỹ thuật v1.0 & tài liệu thiết kế lược đồ được GVHD phê duyệt. |
| **WP2** | Mở rộng cụm Docker hiện có sang **Delta Lake ACID** (`_delta_log`, `OPTIMIZE`, Z-Order); nạp đầy đủ tập **PaySim** (6,36M dòng) & sinh **TPCx-AI UC10** (`SF1`, `SF3`, `SF10`); thực nghiệm Tầng 1–2 (`Zstd`/`Snappy`/`Dict`/`RLE`, đẩy phép chiếu/lọc sớm) *(MT1, MT2)*. | 01/2027 – 02/2027 *(Tháng 2–3)* | Sẵn sàng chuyển tiếp | Bảng Delta Lake vận hành ổn định trên MinIO S3; đo xong cấu hình `B0`, `S1`, `S2`. |
| **WP3** | Tích hợp động cơ vector hóa C++/SIMD **DuckDB** đọc trực tiếp Delta Lake xuất **Apache Arrow Zero-copy** (Tầng 3); lập trình mô-đun **Feature Store Point-in-Time Join** (*Semijoin*, kiểm tra phân vị, tái sử dụng lát cắt *delta*) và bộ kiểm thử đơn vị chống rò rỉ dữ liệu *(MT2)*. | 03/2027 – 04/2027 *(Tháng 4–5)* | Kế hoạch | Vượt qua 100% kiểm thử **0% Data Leakage**; đo xong cấu hình `S3`, `S4`. |
| **WP4** | Xây dựng đường ống nạp huấn luyện **tf.data** (`interleave`, `map`, `prefetch`, `AUTOTUNE`) tích hợp **bộ nhớ đệm chia sẻ liên tác vụ** theo chữ ký $(\text{delta\_version}, \mathcal{H})$ (Tầng 5); ghép nối khép kín 5 tầng và huấn luyện mô hình phát hiện gian lận (*LightGBM, XGBoost, MLP*) *(MT2)*. | 04/2027 – 05/2027 *(Tháng 5–6)* | Kế hoạch | Đường ống 5 tầng chạy thông suốt đầu-cuối; hoàn tất cấu hình `S5` trên 10 lượt dò siêu tham số. |
| **WP5** | Tự động hóa và chạy toàn bộ **Giao thức Kiểm chứng Đầu-Cuối 5 bước tăng dần** (`B0`, `S1`–`S5`, tối thiểu 05 lần lặp/cấu hình, tách bạch *Cold/Warm Cache*); chạy kiểm định *Mann-Whitney U / Wilcoxon* ($\alpha = 0,05$), đánh giá PR-AUC/ROC-AUC/F1-Score và phân tích đánh đổi liên tầng *(MT3)*. | 05/2027 – 06/2027 *(Tháng 6–7)* | Kế hoạch | Bộ số liệu định lượng hoàn chỉnh (JSON/CSV) + bộ biểu đồ thực nghiệm chuẩn 300 DPI. |
| **WP6** | Đóng gói phát hành kho mã nguồn mở `OpenML-LakeOpt` trên GitHub kèm hướng dẫn tái lập bằng Docker; hoàn thiện Báo cáo tổng kết NCKHSV, biên soạn và gửi đăng **01 bài báo khoa học**; tập dượt bảo vệ nghiệm thu *(MT4)*. | 06/2027 – 07/2027 *(Tháng 7–8)* | Kế hoạch | Kho mã nguồn mở phát hành v1.0, nộp bài báo khoa học và bảo vệ nghiệm thu đạt yêu cầu. |

*Cơ chế quản trị tiến độ và kiểm soát rủi ro:* Nhóm áp dụng quản lý mã nguồn theo nhánh tính năng trên Git (`main` / `feat/layer-1..5`), tích hợp kiểm thử tự động cho toàn vẹn dữ liệu và điều kiện nhân quả $t_{\text{feat}} \le t_{\text{obs}}$, tổ chức họp đồng bộ tiến độ định kỳ **02 tuần/lần** cùng Giảng viên hướng dẫn **Vũ Ngọc Thanh Sang** để kịp thời điều chỉnh khi phát sinh rủi ro về bộ nhớ RAM ở quy mô `SF10` (xử lý bằng chia nhỏ lô vi mô và tinh chỉnh giới hạn bộ nhớ DuckDB).

## 3.6. Phân công thực hiện chi tiết theo 05 tầng kiến trúc

Khác với giai đoạn khảo cứu tài liệu ban đầu, ở giai đoạn triển khai đề tài `OpenML-LakeOpt`, mỗi thành viên lớp `DCT123C4` chịu trách nhiệm trực tiếp phát triển mã nguồn, kiểm thử và bàn giao sản phẩm kỹ thuật cho các tầng kiến trúc và gói công việc tương ứng (bảo đảm phân bổ khối lượng đồng đều **25% mỗi thành viên**):

| Thành viên & MSSV | Vai trò & Gói việc phụ trách | Nhiệm vụ kỹ thuật triển khai cụ thể | Mô-đun bàn giao & Tiêu chí hoàn thành |
| :--- | :--- | :--- | :--- |
| **Võ Huỳnh Minh Sang** (`3123411256`) | **Chủ nhiệm đề tài / Nhóm trưởng** — Chủ trì **WP1, WP4, WP6**; phụ trách **Tầng 2** & **Tầng 5** | Điều phối tiến độ chung và họp báo cáo GVHD; thiết kế giao thức truyền gợi ý ngữ nghĩa $\mathcal{H}$; triển khai nâng cấp bảng **Delta Lake ACID** (phân vùng, `OPTIMIZE`, Z-Order, *Time Travel*); xây dựng đường ống **tf.data** (`AUTOTUNE`, bộ nhớ đệm chia sẻ liên tác vụ); tổng biên tập báo cáo tổng kết và bài báo khoa học. | Mô-đun `semantic_hints/` & `delta_table_manager/` vận hành ACID ổn định; đường ống `tfdata_pipeline/` chạy 10 lượt dò siêu tham số không đọc lặp S3; Bản thảo bài báo khoa học (chuẩn IEEE) và Báo cáo tổng kết NCKHSV hoàn chỉnh. |
| **Nguyễn Đình Cường** (`3123411043`) | **Thành viên 2** — Chủ trì **WP2**, phối hợp **WP5**; phụ trách **Tầng 1** & **MinIO S3** | Triển khai, tối ưu hạ tầng lưu trữ đối tượng **MinIO (S3)** trên Docker; xây dựng kịch bản nạp đầy đủ *PaySim* (6,36M dòng) và sinh chuẩn *TPCx-AI UC10* (`SF1`–`SF10`); thực nghiệm so sánh cấu hình nén cột (**Parquet Zstd/Snappy/Dictionary/RLE**) kết hợp đẩy phép chiếu/lọc sớm theo nguyên lý *BtrBlocks*; đo đạc tỷ lệ nén và lưu lượng đọc S3. | Cụm `docker-compose.yml` chuẩn hóa 5 tầng; bộ nạp & chuẩn hóa dữ liệu `data_loader/`; mô-đun tối ưu lưu trữ Tầng 1 và báo cáo định lượng dung lượng đĩa – băng thông S3 cho cấu hình `B0`, `S1`. |
| **Châu Quốc Bảo** (`3123411024`) | **Thành viên 3** — Chủ trì **WP3 (Tầng 3), WP5**; phụ trách **DuckDB/Arrow** & **Benchmark** | Cài đặt luồng đọc trực tiếp bảng Delta Lake bằng động cơ vector hóa C++/SIMD **DuckDB** và chuyển giao sang Python qua **Apache Arrow Zero-copy** (thay thế vai trò mã nguồn đóng *Photon*); lập trình khung chạy tự động **Giao thức Kiểm chứng 5 bước tăng dần** (`B0`, `S1`–`S5`), thu thập tự động Median/P95/CPU/RAM ở chế độ *Cold/Warm Cache*, chạy kiểm định thống kê và vẽ biểu đồ kết quả. | Mô-đun `vectorized_engine/` (DuckDB + Arrow Zero-copy); khung tự động hóa `benchmark_runner/` tái lập 100% 06 cấu hình đối chứng; bộ số liệu thực nghiệm JSON/CSV và chuỗi biểu đồ định lượng chuẩn 300 DPI. |
| **Nguyễn Hoàng Long** (`3123411179`) | **Thành viên 4** — Chủ trì **WP3 (Tầng 4)**, phối hợp **WP4, WP5**; phụ trách **Feature Store** & **ML** | Thiết kế và lập trình mô-đun **Feature Store Point-in-Time Join** lấy cảm hứng từ *FeathrPO* (rút gọn *Semijoin* theo `[min_ts, max_ts]`, kiểm tra phân bố phân vị, tái sử dụng đặc trưng *delta*); xây dựng bộ kiểm thử tự động xác minh **0% Data Leakage**; huấn luyện, tinh chỉnh và đối chứng 03 mô hình phát hiện gian lận (*LightGBM, XGBoost, MLP*) theo **PR-AUC, ROC-AUC, F1-Score** và tổng hợp đánh đổi liên tầng. | Mô-đun `feature_store_pit/` kèm bộ unit test vượt qua 100% kiểm chứng chống rò rỉ dữ liệu; kịch bản huấn luyện & đánh giá mô hình gian lận `fraud_models/`; bảng đối chiếu chất lượng mô hình và phân tích đánh đổi 5 tầng. |

## 3.7. Kết quả mong muốn theo từng tầng, sản phẩm đầu ra và khả năng ứng dụng thực tiễn

Để bảo đảm mọi hạng mục phân công đều gắn với đầu ra đo lường được và có giá trị chuyển giao rõ ràng, nhóm xác lập hệ thống **chỉ tiêu kết quả mong muốn theo từng tầng kiến trúc**, **danh mục sản phẩm khoa học – công nghệ cam kết bàn giao** và **khả năng ứng dụng thực tiễn** của toàn khung giải pháp `OpenML-LakeOpt`.

### 3.7.1. Ma trận tiến độ và kết quả mong muốn theo từng tầng kiến trúc

Mỗi tầng trong kiến trúc 5 tầng `OpenML-LakeOpt` được gắn chặt với người phụ trách, mốc tiến độ cụ thể và ngưỡng kết quả mong muốn có thể kiểm chứng khách quan trên hai tập dữ liệu tài chính (*PaySim* 6,36 triệu dòng và *TPCx-AI UC10*):

| Tầng kiến trúc | Phụ trách & Tiến độ | Kết quả mong muốn định lượng & định tính (KPI) | Phương thức kiểm chứng nghiệm thu |
| :--- | :--- | :--- | :--- |
| **Tầng 1:** Định dạng tệp cột & Lưu trữ MinIO S3 | Nguyễn Đình Cường *(WP2: 01–02/2027)* | Giảm **75%–82%** dung lượng đĩa so với JSON thô (≥ 50% so với CSV) bằng Parquet (`Zstd`/`Snappy`/`Dict`/`RLE`); cắt giảm **40%–60%** lượng byte đọc từ MinIO S3 nhờ đẩy phép chiếu/lọc sớm theo tập cột thực dùng $\mathcal{C}_{\text{used}}$; toàn vẹn dữ liệu nạp `100%`. | So sánh dung lượng đĩa, lưu lượng đọc S3 và hàm băm `SHA-256` giữa `S1` và `B0`. |
| **Tầng 2:** Bảng giao dịch ACID Delta Lake & Z-Order | Võ Huỳnh Minh Sang *(WP1–WP2: 12/2026–02/2027)* | Vận hành ổn định Medallion (`Bronze → Silver → Gold`) trên `_delta_log`; `OPTIMIZE` giảm **≥ 80%** số tệp nhỏ; phân vùng thời gian + **Z-Order** theo gợi ý $\mathcal{H}$ đạt tỷ lệ bỏ qua tệp (*Data Skipping*) **60%–75%**; tái lập chính xác **100%** phiên bản dữ liệu huấn luyện qua *Time Travel*. | Đọc nhật ký `_delta_log`, đo số tệp quét thực tế của `S2` so với `S1` và kiểm thử khôi phục phiên bản. |
| **Tầng 3:** Động cơ thực thi vector hóa DuckDB + Arrow | Châu Quốc Bảo *(WP3: 03–04/2027)* | Thay thế hoàn toàn lớp đọc/biến đổi Spark JVM bằng **DuckDB (C++/SIMD) + Apache Arrow Zero-copy**; rút ngắn **2,0×–3,5×** thời gian truy vấn lát cắt thời gian và giảm **≥ 50%** đỉnh bộ nhớ RAM / chi phí tuần tự hóa khi chuyển bảng sang Python ML. | Đo thời gian thực thi (Median, P95) và đỉnh RAM (`psutil`/`tracemalloc`) của `S3` so với `B0`/`S2`. |
| **Tầng 4:** Feature Store *Point-in-Time Join* & Mô hình ML | Nguyễn Hoàng Long *(WP3–WP4: 03–05/2027)* | Đạt **0% rò rỉ dữ liệu tương lai** ($t_{\text{feat}} \le t_{\text{obs}}$ trên mọi giao dịch); tăng tốc phép ghép PIT Join **1,8×–2,8×** nhờ *Semijoin* và tái sử dụng lát cắt *delta*; chất lượng phân loại gian lận (*LightGBM, XGBoost, MLP*) giữ ổn định với độ lệch **PR-AUC, ROC-AUC, F1-Score < ±0,5%** so với `B0`. | Chạy bộ unit test kiểm tra nhân quả thời gian (`100%` pass) và đối chiếu chỉ số ML trên tập kiểm thử 15% cuối. |
| **Tầng 5:** Đường ống nạp `tf.data` & Bộ nhớ đệm chia sẻ | Võ Huỳnh Minh Sang *(WP4: 04–05/2027)* | Tăng thông lượng nạp mẫu (`samples/giây`) **2,0×–4,0×** so với nạp Python tuần tự nhờ `interleave`/`map`/`prefetch`/`AUTOTUNE`; giảm **60%–75%** tổng thời gian chuẩn bị dữ liệu trên chuỗi **10 lượt dò siêu tham số** liên tiếp nhờ bộ nhớ đệm chia sẻ theo $(\text{delta\_version}, \mathcal{H})$. | Đo thông lượng nạp mẫu và tổng thời gian chạy 10 lượt tuning của `S5` ở hai chế độ *Cold/Warm Cache*. |
| **Toàn hệ thống đầu-cuối (`S5` vs `B0`)** | Cả nhóm 4 thành viên *(WP5–WP6: 05–07/2027)* | Rút ngắn tổng thời gian chuẩn bị – nạp tập huấn luyện đầu-cuối đạt mục tiêu **40%–60%** (kiểm định *Mann-Whitney U / Wilcoxon*, $p < 0,05$, tối thiểu 05 lần lặp độc lập); khả năng mở rộng ổn định từ `SF1` đến `SF10`; tái lập `100%` bằng một lệnh Docker Compose. | Chạy trọn bộ benchmark 5 bước tự động (`B0`, `S1`–`S5`), xuất báo cáo thống kê và kiểm chứng tái lập trên máy sạch. |

### 3.7.2. Danh mục sản phẩm khoa học – công nghệ và yêu cầu chất lượng cần đạt

Ngoài *Báo cáo tổng kết đề tài*, nhóm cam kết bàn giao đầy đủ **04 nhóm sản phẩm khoa học và công nghệ** đáp ứng yêu cầu chất lượng cụ thể sau:

| STT | Chủng loại sản phẩm | Mô tả chi tiết và yêu cầu về chất lượng cần đạt | Số lượng (đơn vị) |
| :-: | :--- | :--- | :-: |
| **1** | **Bài báo khoa học** | Trình bày đầy đủ kiến trúc khung tối ưu hóa xuyên tầng `OpenML-LakeOpt`, cơ chế truyền gợi ý ngữ nghĩa và kết quả thực nghiệm kiểm chứng đầu-cuối 5 bước trên bài toán phát hiện gian lận tài chính (*PaySim*, *TPCx-AI UC10*); gửi đăng **Tạp chí Khoa học Trường Đại học Sài Gòn** hoặc **Kỷ yếu Hội thảo Khoa học Sinh viên / Hội nghị quốc gia chuyên ngành CNTT (FAIR/RIVF)**; tuân thủ chuẩn trích dẫn IEEE và quy định về liêm chính học thuật. | **01 bài** |
| **2** | **Sản phẩm phần mềm — Bộ khung mã nguồn mở `OpenML-LakeOpt`** | Kho mã nguồn mở công khai trên GitHub đóng gói hoàn chỉnh bằng Docker Compose gồm 05 phân hệ: (i) Hạ tầng lưu trữ cột MinIO S3 + bộ nạp dữ liệu (`data_loader/`); (ii) Bộ quản trị bảng Delta Lake & gợi ý ngữ nghĩa (`semantic_hints/`, `delta_table_manager/`); (iii) Lớp đọc vector hóa DuckDB + Arrow Zero-copy (`vectorized_engine/`); (iv) Mô-đun Feature Store PIT Join kèm bộ kiểm thử đơn vị 0% Data Leakage (`feature_store_pit/`); (v) Đường ống `tf.data` chia sẻ & kịch bản huấn luyện mô hình gian lận (`tfdata_pipeline/`, `fraud_models/`). Yêu cầu cài đặt chạy thông suốt trên máy tính cấu hình phổ thông (RAM ≥ 16 GB). | **01 bộ** |
| **3** | **Bộ công cụ kiểm chứng và tập dữ liệu kết quả thực nghiệm mở** | Khung chạy tự động **Giao thức Kiểm chứng Đầu-Cuối 5 bước tăng dần** (`benchmark_runner/`) cho 06 cấu hình (`B0`, `S1`–`S5`) tách biệt *Cold/Warm Cache*, kèm tập số liệu đo đạc định lượng (`JSON/CSV`), kịch bản kiểm định thống kê phi tham số và mã Python xuất toàn bộ biểu đồ chuẩn 300 DPI giúp tái lập 100% kết quả công bố. | **01 bộ** |
| **4** | **Tài liệu hướng dẫn triển khai và học liệu thực hành mở** | Bộ tài liệu kỹ thuật hướng dẫn cài đặt từng bước (README, sơ đồ kiến trúc, kịch bản lab thực hành Lakehouse–MLOps) và bộ khuyến nghị cấu hình tối ưu xuyên tầng theo quy mô dữ liệu dành cho sinh viên và kỹ sư dữ liệu. | **01 bộ** |

*Cam kết của chủ nhiệm và nhóm thực hiện đề tài:* Toàn bộ thiết kế, mã nguồn tích hợp, số liệu thực nghiệm và sản phẩm công bố của đề tài được thực hiện trung thực, có trích dẫn minh bạch các công trình nền tảng và không trùng lặp với bất kỳ công trình khoa học nào đã công bố trước đó.

### 3.7.3. Khả năng sử dụng thực tiễn và địa chỉ ứng dụng

Sản phẩm đầu ra của đề tài không chỉ có ý nghĩa học thuật mà sở hữu **khả năng triển khai sử dụng thực tiễn cao** cho ba nhóm đối tượng và địa chỉ ứng dụng cụ thể:

1. **Ứng dụng trực tiếp trong đào tạo và nghiên cứu tại Trường Đại học Sài Gòn (Khoa Công nghệ Thông tin):**
   - Bộ mã nguồn `OpenML-LakeOpt` đóng gói bằng Docker vận hành trực tiếp trên máy tính phòng thực hành phổ thông (không cần tài khoản đám mây trả phí), có thể đưa ngay vào làm **bài thực hành chuẩn hóa / đồ án mẫu** cho các học phần *Nhập môn Dữ liệu lớn*, *Kho dữ liệu*, *Học máy* và *Phương pháp Nghiên cứu Khoa học*.
   - Giúp sinh viên tiếp cận trọn vẹn tư duy kỹ thuật hệ thống đầu-cuối (từ lưu trữ đối tượng S3, bảng ACID Delta Lake, truy vấn vector hóa DuckDB/Arrow, xây dựng Feature Store chống rò rỉ dữ liệu đến tối ưu đường ống huấn luyện `tf.data`).
2. **Ứng dụng tại doanh nghiệp vừa và nhỏ (SMEs) và các tổ chức Tài chính – Fintech Việt Nam:**
   - Giải quyết bài toán thực tế về chi phí và bảo mật dữ liệu: nhiều doanh nghiệp Fintech/ngân hàng vừa và nhỏ cần huấn luyện lặp lại mô hình **phát hiện gian lận giao dịch, chấm điểm tín dụng hoặc phòng chống rửa tiền (AML)** trên dữ liệu chuỗi thời gian nhạy cảm, nhưng bị rào cản chi phí bản quyền đắt đỏ của nền tảng đám mây đóng (Databricks/Photon) hoặc yêu cầu lưu trữ dữ liệu nội bộ (*on-premise*).
   - Khung `OpenML-LakeOpt` cung cấp bản thiết kế tham chiếu **100% mã nguồn mở (*no vendor lock-in*)**, dễ dàng triển khai ngay trên cụm máy chủ nội bộ của doanh nghiệp để rút ngắn chu kỳ huấn luyện mô hình, loại bỏ lỗi rò rỉ dữ liệu thời gian và tiết kiệm đáng kể chi phí vận hành hạ tầng.
3. **Ứng dụng làm chuẩn đối chứng mở cho cộng đồng nghiên cứu khoa học dữ liệu:**
   - **Giao thức kiểm chứng đầu-cuối 5 bước tăng dần** cùng bộ kiểm thử **0% Data Leakage** cung cấp một hệ quy chiếu thống nhất, công bằng và tái lập được để các nhóm nghiên cứu kế tiếp đánh giá khách quan các thuật toán nén cột mới, động cơ SQL mới hoặc chiến lược lưu đệm mới trong chuỗi hạ tầng ML đầu-cuối.

## 3.8. Dự trù kinh phí và nguồn lực thực hiện

### 3.8.1. Dự trù kinh phí thực hiện đề tài (3.000.000 đồng)

Tổng kinh phí dự trù thực hiện đề tài là **3.000.000 đồng** *(Ba triệu đồng chẵn — nguồn Ngân sách Nhà nước dành cho đề tài nghiên cứu khoa học sinh viên cấp Trường Loại C; nguồn kinh phí khác: 0 đồng)*. Bảng phân bổ chi tiết các khoản chi được xây dựng sát với nội dung và phương pháp nghiên cứu như sau:

| TT | Hạng mục và nội dung chi tiết | Kinh phí (đồng) | Tỷ trọng | Mục đích sử dụng & Yêu cầu chứng từ |
| :-: | :--- | --: | :-: | :--- |
| **1** | **Chi tiền công thực hiện đề tài** *(Tổng mục 1)* | **2.000.000** | **66,7%** | Thanh toán thù lao nghiên cứu theo bảng phân công thành viên |
| 1.1 | Thù lao chủ nhiệm đề tài, quản lý và điều phối chung | 500.000 | 16,7% | Điều phối tiến độ 08 tháng, rà soát chất lượng và ghép nối 5 tầng |
| 1.2 | Điều tra, khảo sát ban đầu, xây dựng đề cương và thuyết minh | 500.000 | 16,7% | Khảo cứu 05 công trình lõi, hoàn thiện thuyết minh và thiết kế kiến trúc |
| 1.3 | Nghiên cứu kỹ thuật, tổng hợp tài liệu và viết báo cáo tổng kết | 1.000.000 | 33,3% | Triển khai mã nguồn `OpenML-LakeOpt`, viết báo cáo tổng kết & bài báo |
| **2** | **Chi thuê khoán chuyên môn** *(Tổng mục 2)* | **400.000** | **13,3%** | Hỗ trợ kỹ thuật đo đạc và xử lý số liệu thực nghiệm |
| 2.1 | Phân tích mẫu thí nghiệm, đo đạc và xử lý kết quả benchmark | 400.000 | 13,3% | Kiểm định thống kê đa quy mô (`PaySim`, `TPCx-AI UC10`) & chuẩn hóa số liệu |
| **3** | **Mua nguyên vật liệu, tài liệu nghiên cứu** *(Tổng mục 3)* | **200.000** | **6,7%** | Phải có hóa đơn hợp lệ *(xuất hóa đơn VAT nếu vượt quá 200.000đ)* |
| 3.1 | Tài liệu tham khảo và học liệu chuyên khảo | 200.000 | 6,7% | Bổ sung tài liệu chuyên sâu về Lakehouse, Feature Store và MLOps |
| **4** | **Chi phí khác** *(Tổng mục 4)* | **400.000** | **13,3%** | Phải có hóa đơn hợp lệ *(xuất hóa đơn VAT nếu vượt quá 200.000đ)* |
| 4.1 | Phí tham dự hội nghị / hội thảo khoa học chuyên ngành | 200.000 | 6,7% | Tham dự hội thảo chuyên ngành và trình bày kết quả nghiên cứu |
| 4.2 | In ấn, photocopy và đóng quyển tài liệu nghiệm thu | 200.000 | 6,7% | In thuyết minh, báo cáo tổng kết, biểu đồ màu và hồ sơ bảo vệ |
| | **TỔNG KINH PHÍ THỰC HIỆN ĐỀ TÀI** | **3.000.000** | **100,0%** | *Bằng chữ: Ba triệu đồng chẵn.* |

### 3.8.2. Nguồn lực hạ tầng kỹ thuật và đánh giá hiệu quả chi phí triển khai

Mặc dù ngân sách tài chính ở mức tiết kiệm của đề tài sinh viên (**3.000.000 đồng**), dự án vẫn hoàn toàn khả thi về mặt kỹ thuật nhờ chiến lược tối ưu tổng chi phí sở hữu (*Total Cost of Ownership — TCO*) dựa trên ba nguồn lực tận dụng thực tế:

| Nhóm nguồn lực | Cấu hình / Công cụ triển khai thực tế của nhóm | Chi phí phát sinh | Giá trị tiết kiệm so với giải pháp thương mại |
| :--- | :--- | --: | :--- |
| **Phần mềm & Công nghệ 5 tầng** | 100% mã nguồn mở đóng gói Docker: **MinIO (S3)**, **Apache Parquet**, **Delta Lake**, **DuckDB**, **Apache Arrow**, **Python Feature Store**, **TensorFlow tf.data**, **LightGBM/XGBoost/MLP** | **0 đ** | Triệt tiêu hoàn toàn phí bản quyền và phí tính toán theo giờ (*DBU/Cloud Compute*) so với thuê cụm Databricks + Photon (ước tính tốn 15–30 triệu đồng cho 08 tháng thử nghiệm lặp lại). |
| **Hạ tầng phần cứng thí nghiệm** | Tận dụng 04 máy tính cá nhân của thành viên (`CPU ≥ 8 luồng`, `RAM 16–32 GB`, `SSD NVMe ≥ 512 GB`) kết hợp máy chủ phòng thực hành Khoa CNTT – ĐH Sài Gòn | **0 đ** | Đủ năng lực vận hành cụm container giả lập phân tán, nạp đầy đủ tập *PaySim* (6,36M giao dịch) và đo *Cold/Warm Cache* trên *TPCx-AI UC10* (`SF1`–`SF10`). |
| **Dữ liệu & Quản trị mã nguồn** | Bộ dữ liệu học thuật mở *PaySim* (Kaggle), bộ sinh chuẩn *TPCx-AI*, quản lý phiên bản Git/GitHub và tự động hóa kiểm thử cục bộ | **0 đ** | Bảo đảm tính minh bạch, không phát sinh chi phí mua dữ liệu thương mại và cho phép cộng đồng tái lập 100% thực nghiệm. |

Sự kết hợp giữa **nguyên mẫu tiền đề đã kiểm chứng**, **kế hoạch 06 gói công việc phân kỳ rõ ràng**, **phân công gắn trách nhiệm từng thành viên** và **dự trù kinh phí 3.000.000 đồng tối ưu bằng 100% công nghệ mã nguồn mở** giúp đề xuất `OpenML-LakeOpt` chuyển từ khung ý tưởng học thuật thành một kế hoạch thực thi cụ thể, đo lường được và khả thi cao ngay trong điều kiện nghiên cứu sinh viên tại Trường Đại học Sài Gòn.

---

# CHƯƠNG 4: PHẢN BIỆN ĐÁNH ĐỔI LIÊN TẦNG, KIỂM SOÁT RỦI RO VÀ LỘ TRÌNH PHÁT TRIỂN

Chương 4 phân tích năm cặp đánh đổi kỹ thuật khi tích hợp đồng thời năm tầng, làm rõ các điều kiện triển khai – hạn chế hiện tại cùng biện pháp kiểm soát rủi ro, và xác lập lộ trình phát triển ba giai đoạn hướng tới *AI-Ready Lakehouse* nhằm giải đáp trọn vẹn RQ3.

## 4.1. Phân tích năm cặp đánh đổi kỹ thuật xuyên tầng

| Cặp tầng liên kết | Sự đánh đổi (Trade-off) | Phân tích kỹ thuật và cách xử lý trong `OpenML-LakeOpt` |
| :--- | :--- | :--- |
| Tầng 1 ↔ Tầng 2 | Tốc độ giải nén tối đa vs. Độ phổ cập chuẩn mở | Nén nhẹ kiểu BtrBlocks giải nén nhanh vượt trội nhưng thiếu tương thích sẵn với hệ sinh thái Delta Lake; `OpenML-LakeOpt` cân bằng bằng Parquet cấu hình nhẹ (`Snappy`/`Zstd` mức thấp + Dictionary/RLE) kết hợp đẩy phép chiếu sớm. |
| Tầng 2 ↔ Tầng 3 | Tính nhất quán ACID chặt vs. Độ trễ ghi thời gian thực | Nhật ký `_delta_log` và OCC đảm bảo ACID/Time Travel nhưng dễ xung đột khi ghi nhỏ liên tục; khắc phục bằng gom lô micro-batch và chạy `OPTIMIZE` định kỳ. |
| Tầng 3 ↔ Tầng 4 | Tốc độ Vectorized C++/SIMD vs. Tính linh hoạt UDF Python/ML | Động cơ C++ (Photon/DuckDB) tăng tốc mạnh toán tử SQL nhưng suy giảm khi rơi về Python UDF; giải quyết bằng viết phép *ASOF/PIT Join* trực tiếp trong SQL vector hóa và truyền bảng đặc trưng qua Apache Arrow Zero-copy. |
| Tầng 4 ↔ Object Store | Tính toán sẵn (*Pre-computation*) vs. Chi phí lưu trữ & Độ tươi | Vật chất hóa toàn bộ đặc trưng gây phình dung lượng đĩa, còn tính động lại tốn CPU; giải quyết bằng tái sử dụng lát cắt *delta* theo ngân sách dung lượng. |
| Tầng 4 ↔ Tầng 5 & GPU/CPU | Tiền xử lý trực tuyến linh hoạt vs. Băng thông mạng & Tính lặp lại | `tf.data` tránh phình đĩa nhưng đọc lặp dữ liệu khi dò siêu tham số; giải quyết bằng cơ chế gợi ý ngữ nghĩa cắt cột sớm kết hợp bộ nhớ đệm chia sẻ theo khóa băm $(\text{delta\_version}, \mathcal{H})$. |

## 4.2. Điều kiện triển khai, hạn chế hiện tại và kiểm soát rủi ro kỹ thuật

Bên cạnh các nhóm đối tượng và địa chỉ ứng dụng đã xác lập tại Mục 3.7.3 (đào tạo đại học, doanh nghiệp Fintech/SMEs và cộng đồng nghiên cứu mở), việc vận hành `OpenML-LakeOpt` trong thực tiễn cần lưu ý ba điều kiện biên và biện pháp kiểm soát rủi ro kỹ thuật sau:
- **Giới hạn bộ nhớ trên máy đơn (*Single-node Memory Envelope*):** Động cơ vector hóa DuckDB đạt tốc độ vượt trội khi dữ liệu trung gian vừa bộ nhớ RAM; với tập *TPCx-AI UC10* ở quy mô `SF10` hoặc dữ liệu doanh nghiệp vượt 32 GB, cần bật cơ chế tràn đĩa tạm (*out-of-core spilling* trên SSD NVMe) và phân mảnh cửa sổ thời gian khi thực hiện *Point-in-Time Join*.
- **Phạm vi kiểu dữ liệu giai đoạn hiện tại:** Phiên bản v1.0 của `OpenML-LakeOpt` tập trung tối ưu cho dữ liệu bảng có cấu trúc và chuỗi thời gian giao dịch tài chính; các loại dữ liệu phi cấu trúc (hình ảnh, văn bản chứng từ, vector nhúng LLM) được quy hoạch cho Giai đoạn 2 của lộ trình phát triển.
- **Kỷ luật đồng bộ phiên bản đặc trưng:** Cơ chế bộ nhớ đệm chia sẻ theo khóa băm $(\text{delta\_version}, \mathcal{H})$ yêu cầu mọi thay đổi về logic tính đặc trưng hoặc luật gán nhãn phải tăng phiên bản bảng Delta Lake tương ứng để tránh đọc nhầm bản đệm cũ (*stale cache*).

## 4.3. Lộ trình phát triển nghiên cứu ba giai đoạn

Trên nền tảng thiết kế của đề tài hiện tại, nhóm xác lập lộ trình phát triển khoa học và công nghệ theo **03 giai đoạn mở rộng rõ ràng**:

1. **Giai đoạn 1 — Bộ tối ưu hóa chi phí xuyên tầng tự động (Unified Cross-layer Cost-based Optimizer):** Nâng cấp cơ chế truyền gợi ý ngữ nghĩa từ mức bán tự động sang bộ tối ưu tự hành, kết hợp ước lượng phân vị *KLL sketches* với mô hình học máy dự báo chi phí I/O–CPU để hệ thống tự động chọn lược đồ nén, khóa Z-Order, bảng đặc trưng nên vật chất hóa và dung lượng bộ nhớ đệm chia sẻ theo tải thực tế.
2. **Giai đoạn 2 — Mở rộng sang kiến trúc AI-Ready Lakehouse đa phương thức và Vector/RAG:** Mở rộng tầng bảng Delta Lake để lưu trữ nguyên bản dữ liệu phi cấu trúc (ảnh, văn bản chứng từ tài chính) cùng các cột vector nhúng độ chính xác thấp (`FP16`, `BF16`, quantized vectors), tích hợp chỉ mục tìm kiếm vector gần đúng (HNSW/IVF-PQ) vào động cơ vector hóa C++ và bổ sung toán tử `map + groupby + batch fusion` cho đường ống nạp chuỗi văn bản phục vụ truy xuất tăng cường (RAG) và tinh chỉnh mô hình ngôn ngữ lớn (LLM).
3. **Giai đoạn 3 — Triển khai cụm phân tán đám mây và phục vụ đặc trưng thời gian thực (Online Feature Serving):** Mở rộng kiểm chứng từ cụm container đơn máy sang cụm đa nút Kubernetes tích hợp *Apache Arrow Flight* và `tf.data.service`, đồng thời đồng bộ luồng đặc trưng từ Delta Lake Streaming sang kho truy xuất độ trễ mili giây (Redis/RocksDB) cho bài toán cảnh báo gian lận thanh toán trực tuyến.

---

# CHƯƠNG 5: KẾT LUẬN VÀ TÀI LIỆU THAM KHẢO

## 5.1. Kết luận tổng quát

Báo cáo đã chuyển hóa thành công từ nền tảng khảo cứu năm công trình quốc tế đỉnh cao giai đoạn 2020–2023 (*BtrBlocks, Delta Lake, Photon, FeathrPO, tf.data*) thành một **đề án nghiên cứu và triển khai hoàn chỉnh có mục tiêu đo lường được, phương pháp đề xuất mới, kế hoạch thực thi – phân công – kinh phí cụ thể và lộ trình phát triển rõ ràng**:
- **Giải đáp RQ1:** Làm rõ quy luật dịch chuyển nút thắt qua năm tầng và chỉ ra bốn khoảng trống nghiên cứu cốt lõi khi kết hợp bối cảnh quốc tế với thực trạng nghiên cứu trong nước.
- **Giải đáp RQ2:** Đề xuất **Khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt** cùng **Cơ chế truyền gợi ý ngữ nghĩa xuyên tầng** (kết hợp Delta Lake, DuckDB + Apache Arrow Zero-copy, *Point-in-Time Join* 0% *Data Leakage* và bộ nhớ đệm chia sẻ `tf.data`), đồng thời cụ thể hóa thành **kế hoạch triển khai 08 tháng (WP1–WP6)** trên nền tảng nguyên mẫu đã kiểm chứng, **phân công chi tiết 04 thành viên**, **kết quả mong muốn định lượng theo 05 tầng**, **04 nhóm sản phẩm khoa học – công nghệ**, **khả năng ứng dụng thực tiễn** và **dự trù kinh phí 3.000.000 đồng** (tối ưu 0 đồng chi phí bản quyền phần mềm).
- **Giải đáp RQ3:** Thiết kế **Giao thức kiểm chứng đầu-cuối 5 bước tăng dần (B0, S1–S5)** trên hai tập dữ liệu phát hiện gian lận tài chính (*PaySim* 6,36 triệu dòng và *TPCx-AI UC10*), hệ thống hóa năm cặp đánh đổi liên tầng, xác định các điều kiện biên – kiểm soát rủi ro kỹ thuật và vạch rõ lộ trình phát triển ba giai đoạn hướng tới *AI-Ready Lakehouse*.

## 5.2. Danh mục tài liệu tham khảo (Chuẩn IEEE)

[1] M. Kuschewski, D. Sauerwein, A. Alhomssi, and V. Leis, "BtrBlocks: Efficient Columnar Compression for Data Lakes," *Proc. ACM Manag. Data (PACMMOD)*, vol. 1, no. 2, Art. 118, pp. 118:1–118:26, Jun. 2023, doi: `10.1145/3589263`.

[2] M. Armbrust, T. Das, L. Sun, B. Yavuz, S. Zhu, M. Murthy, et al., "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores," *Proc. VLDB Endow.*, vol. 13, no. 12, pp. 3411–3424, Aug. 2020, doi: `10.14778/3415478.3415560`.

[3] A. Behm, S. Palkar, U. Agarwal, T. Armstrong, D. Cashman, A. Dave, et al., "Photon: A Fast Query Engine for Lakehouse Systems," in *Proc. 2022 ACM SIGMOD Int. Conf. Management of Data (SIGMOD '22)*, Philadelphia, PA, USA, Jun. 2022, pp. 2326–2339, doi: `10.1145/3514221.3526054`.

[4] R. Liu, K. Park, F. Psallidas, X. Zhu, R. Sen, M. Interlandi, et al., "Optimizing Data Pipelines for Machine Learning in Feature Stores," *Proc. VLDB Endow.*, vol. 16, no. 13, pp. 4230–4239, Aug. 2023, doi: `10.14778/3625054.3625060`.

[5] D. G. Murray, J. Šimša, A. Klimovic, and I. Indyk, "tf.data: A Machine Learning Data Processing Framework," *Proc. VLDB Endow.*, vol. 14, no. 12, pp. 2945–2958, Aug. 2021, doi: `10.14778/3476311.3476374`.

[6] M. Armbrust, R. S. Xin, C. Lian, Y. Huai, D. Liu, J. K. Bradley, et al., "Spark SQL: Relational Data Processing in Spark," in *Proc. 2015 ACM SIGMOD Int. Conf. Management of Data*, Melbourne, Australia, May 2015, pp. 1383–1394, doi: `10.1145/2723372.2742797`.

[7] P. A. Boncz, T. Neumann, and V. Leis, "FSST: Fast Random Access String Compression," *Proc. VLDB Endow.*, vol. 13, no. 11, pp. 2649–2661, Jul. 2020.

[8] D. Abadi, P. A. Boncz, S. Harizopoulos, S. Idreos, and S. Madden, "The Design and Implementation of Modern Column-Oriented Database Systems," *Foundations and Trends in Databases*, vol. 5, no. 3, pp. 197–280, 2013.

[9] P. A. Boncz, M. Zukowski, and N. Nes, "MonetDB/X100: Hyper-Pipelining Query Execution," in *Proc. 2nd Biennial Conf. Innovative Data Systems Research (CIDR)*, Asilomar, CA, USA, Jan. 2005, pp. 225–237.

[10] T. Kersten, V. Leis, A. Kemper, T. Neumann, A. Pavlo, and P. Boncz, "Everything You Always Wanted to Know About Compiled and Vectorized Queries But Were Afraid to Ask," *Proc. VLDB Endow.*, vol. 11, no. 13, pp. 2209–2222, Sep. 2018, doi: `10.14778/3275366.3275370`.

[11] D. Lemire and L. Boytsov, "Decoding billions of integers per second through vectorization," *Software: Practice and Experience*, vol. 45, no. 1, pp. 1–29, 2015.

[12] P. Mattson, C. Cheng, G. Diamos, C. Coleman, P. Micikevicius, D. Patterson, et al., "MLPerf Training Benchmark," in *Proc. Machine Learning and Systems (MLSys)*, vol. 2, pp. 336–349, 2020.

[13] M. Abadi, P. Barham, J. Chen, Z. Chen, A. Davis, J. Dean, et al., "TensorFlow: A System for Large-Scale Machine Learning," in *Proc. 12th USENIX Symp. Operating Systems Design and Implementation (OSDI)*, 2016, pp. 265–283.

[14] M. Armbrust, A. Ghodsi, R. Xin, and M. Zaharia, "Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics," in *Proc. 11th Conf. Innovative Data Systems Research (CIDR)*, Jan. 2021.

[15] M. Raasveldt and H. Mühleisen, "DuckDB: An Embeddable Analytical Database," in *Proc. 2019 ACM SIGMOD Int. Conf. Management of Data (SIGMOD '19)*, Amsterdam, Netherlands, Jun. 2019, pp. 1981–1984, doi: `10.1145/3299869.3320212`.

[16] E. A. Lopez-Rojas, A. Elmir, and S. Axelsson, "PaySim: A Financial Mobile Money Simulator for Fraud Detection," in *Proc. 28th European Modeling and Simulation Symposium (EMSS)*, Sep. 2016, pp. 249–255; và C. Bruecke et al., "TPCx-AI — An Industry Standard Benchmark for Artificial Intelligence and Machine Learning Systems," *Proc. VLDB Endow.*, vol. 15, no. 12, pp. 3646–3658, 2022.

---

# PHỤ LỤC: DANH MỤC VÀ BỘ SƯU TẬP HÌNH ẢNH TỐI GIẢN

Phụ lục tổng hợp toàn bộ 14 hình ảnh khoa học được lập trình thống nhất bằng Python (`matplotlib`, 300 DPI) theo phong cách học thuật tối giản (bảng màu đơn sắc Navy–Xám, không họa tiết gạch chéo/chấm bi, nhãn ngắn gọn).

## A.1. Danh mục tổng hợp toàn bộ hình ảnh trong báo cáo

| STT | Ký hiệu | Tên hình ảnh | Phạm vi | Tệp ảnh (`clean_v2/`) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Hình 2.1 | Cây quyết định mã hóa đệ quy của BtrBlocks | BtrBlocks (SIGMOD 2023) | `Hinh_2_1_BtrBlocks_CayNen.png` |
| 2 | Hình 2.2 | Thông lượng quét S3 và hiệu quả chi phí BtrBlocks vs Parquet | BtrBlocks (SIGMOD 2023) | `Hinh_2_2_BtrBlocks_S3Scan.png` |
| 3 | Hình 2.3 | Kiến trúc đường ống Medallion trên Delta Lake | Delta Lake (PVLDB 2020) | `Hinh_2_3_DeltaLake_Medallion.png` |
| 4 | Hình 2.4 | Thời gian thực thi TPC-DS 1 TB Power Test | Delta Lake (PVLDB 2020) | `Hinh_2_4_DeltaLake_TPCDS.png` |
| 5 | Hình 2.5 | Hệ số tăng tốc và tỷ lệ thời gian cắt giảm của Delta Lake | Delta Lake (Phân tích) | `Hinh_2_5_DeltaLake_Speedup.png` |
| 6 | Hình 2.6 | Kiến trúc động cơ vector hóa Photon trong Databricks Runtime | Photon (SIGMOD 2022) | `Hinh_2_6_Photon_Arch.png` |
| 7 | Hình 2.7 | Hiệu quả Adaptive Join Compaction trên TPC-DS Q24 | Photon (SIGMOD 2022) | `Hinh_2_7_Photon_Q24.png` |
| 8 | Hình 2.8 | Kiến trúc tích hợp các mô-đun tối ưu của FeathrPO | FeathrPO (PVLDB 2023) | `Hinh_2_8_FeathrPO_Arch.png` |
| 9 | Hình 2.9 | Hệ số cải thiện hiệu năng PIT Join của FeathrPO | FeathrPO (PVLDB 2023) | `Hinh_2_9_FeathrPO_Speedup.png` |
| 10 | Hình 2.10 | Mô hình duyệt hai chiều ước lượng độ trễ của AUTOTUNE | tf.data (PVLDB 2021) | `Hinh_2_10_tfdata_Autotune.png` |
| 11 | Hình 2.11 | Hệ số tăng tốc huấn luyện đầu-cuối trên MLPerf | tf.data (PVLDB 2021) | `Hinh_2_11_tfdata_MLPerf.png` |
| 12 | Hình 3.1 | Kiến trúc khung tối ưu hóa xuyên tầng mở `OpenML-LakeOpt` | Đề xuất mới (Nhóm 4) | `Hinh_3_1_OpenML_LakeOpt_Arch.png` |
| 13 | Hình 3.2 | Giao thức kiểm chứng đầu-cuối 5 bước tăng dần | Phương pháp đề xuất | `Hinh_3_2_Ablation_Protocol.png` |
| 14 | Hình 3.3 | Tổng hợp định lượng hiệu quả cải thiện từ 05 công trình | Tổng hợp đối chiếu | `Hinh_3_3_TongHop_5Tang.png` |

## A.2. Bộ sưu tập đối chiếu hình ảnh trực quan hóa (300 DPI)

<!-- APPENDIX_GALLERY -->
