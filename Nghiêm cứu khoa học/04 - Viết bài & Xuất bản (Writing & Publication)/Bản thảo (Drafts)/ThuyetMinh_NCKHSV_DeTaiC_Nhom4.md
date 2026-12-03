# THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC CẤP TRƯỜNG CỦA SINH VIÊN

**Đơn vị chủ trì:** Ủy ban Nhân dân Thành phố Hồ Chí Minh — Trường Đại học Sài Gòn  
**Biểu mẫu áp dụng:** Thuyết minh Đề tài Nghiên cứu Khoa học cấp Trường của Sinh viên (ĐH Sài Gòn)

---

## 1. Tên đề tài

**Tiếng Việt:** *Nghiên cứu xây dựng khung tối ưu hóa xuyên tầng và bộ kiểm chứng đầu-cuối cho đường ống dữ liệu học máy trên nền tảng Data Lakehouse mã nguồn mở: Ứng dụng cho bài toán phát hiện gian lận giao dịch tài chính*

**Tiếng Anh:** *Cross-Layer Optimization Framework and End-to-End Benchmark for Machine Learning Data Pipelines on Open-Source Data Lakehouse: An Application to Financial Fraud Detection*

---

## 2. Lĩnh vực nghiên cứu và loại đề tài

- **Lĩnh vực nghiên cứu:** `[x]` Khoa học Kỹ thuật và Công nghệ *(Khoa học Tự nhiên `☐` | Khoa học Y, dược `☐` | Khoa học Nông nghiệp `☐` | Khoa học Xã hội `☐` | Khoa học Nhân văn `☐`)*
- **Loại đề tài:** `☐` A1 | `☐` B1 | `☐` B2 | `[x]` **C**

---

## 3. Thời gian thực hiện

**08 tháng** *(dự kiến từ tháng 12/2026 đến tháng 07/2027)*

---

## 4. Chủ nhiệm đề tài

- **Họ và tên:** Võ Huỳnh Minh Sang
- **Chương trình đào tạo:** Công nghệ Thông tin (Đại học chính quy)
- **MSSV:** `3123411256` | **Lớp:** `DCT123C4` | **Khoa:** Công nghệ Thông tin
- **Điện thoại di động:** `[Cập nhật SĐT]` | **E-mail:** `[Cập nhật Email SGU]`

---

## 5. Các thành viên tham gia thực hiện đề tài

| STT | Họ và tên | Đơn vị (MSSV, lớp, CTĐT) | Nội dung nghiên cứu cụ thể được giao | Chữ ký |
| :-: | :--- | :--- | :--- | :-: |
| 1 | Võ Huỳnh Minh Sang *(Chủ nhiệm đề tài)* | `3123411256`, Lớp `DCT123C4`, CTĐT Công nghệ Thông tin | Điều phối chung; thiết kế kiến trúc khung tối ưu xuyên tầng 5 lớp (`OpenML-LakeOpt`); triển khai Tầng 2 (Delta Lake ACID, phân vùng, Z-Order, Time Travel) và Tầng 5 (đường ống nạp dữ liệu `tf.data`, `AUTOTUNE`, bộ nhớ đệm chia sẻ liên tác vụ); biên tập báo cáo tổng kết và bài báo khoa học. | |
| 2 | Nguyễn Đình Cường | `3123411043`, Lớp `DCT123C4`, CTĐT Công nghệ Thông tin | Nghiên cứu và thực nghiệm Tầng 1 (định dạng lưu trữ cột mở Apache Parquet với các lược đồ nén Zstd/Snappy/Dictionary/RLE và đối chứng nguyên lý nén nhẹ đa tầng BtrBlocks, tách rời siêu dữ liệu, đẩy phép chiếu/lọc trên MinIO S3); đo đạc thông lượng I/O và chi phí lưu trữ. | |
| 3 | Châu Quốc Bảo | `3123411024`, Lớp `DCT123C4`, CTĐT Công nghệ Thông tin | Nghiên cứu và triển khai Tầng 3 (động cơ thực thi truy vấn vector hóa C++/SIMD mã nguồn mở DuckDB kết hợp trao đổi không sao chép Apache Arrow trên bảng Delta Lake); thiết kế và tự động hóa bộ kịch bản kiểm chứng hiệu năng đầu-cuối 5 bước tăng dần (*Ablation Benchmark*) và trực quan hóa số liệu. | |
| 4 | Nguyễn Hoàng Long | `3123411179`, Lớp `DCT123C4`, CTĐT Công nghệ Thông tin | Nghiên cứu và triển khai Tầng 4 (lớp Feature Store tối ưu phép ghép chuỗi thời gian *Point-in-Time Join* không rò rỉ dữ liệu lấy cảm hứng từ FeathrPO: ước lượng phân vị, rút gọn *Semijoin*, tái sử dụng đặc trưng và phân vùng thời gian); huấn luyện, đánh giá mô hình học máy phát hiện gian lận tài chính và tổng hợp phân tích đánh đổi liên tầng. | |

---

## 6. Mô tả năng lực nghiên cứu chủ nhiệm và các thành viên

Nhóm nghiên cứu gồm 04 sinh viên lớp `DCT123C4`, Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn, hội tụ đầy đủ nền tảng lý thuyết, kỹ năng nghiên cứu khoa học và kinh nghiệm triển khai hệ thống Dữ liệu lớn – Học máy thực tế:

- **Nền tảng nghiên cứu học thuật đã được kiểm chứng:** Nhóm đã hoàn thành xuất sắc học phần *Phương pháp Nghiên cứu Khoa học trong Công nghệ Thông tin* (đạt điểm tối đa 10/10 giai đoạn giữa kỳ với công trình phân tích chuyên sâu và tái lập trực quan hóa định lượng bài báo *Delta Lake — PVLDB 2020*). Đồng thời, nhóm đã chủ động khảo cứu có hệ thống và tự lập trình bằng Python (`matplotlib`, chuẩn 300 DPI) tái tạo 14 biểu đồ khoa học từ 05 công trình hàng đầu thế giới thuộc kỷ yếu PVLDB và ACM SIGMOD (đạt chuẩn Scopus Q1 / WoS / CORE A\*) giai đoạn 2020–2023.
- **Năng lực triển khai kỹ thuật thực tiễn:** Nhóm đã thiết kế, cài đặt và kiểm chứng thành công hệ thống nguyên mẫu quy trình tiếp nhận – lưu trữ (*Ingestion → Storage*) luồng giao dịch tài chính thời gian thực trên bộ dữ liệu *PaySim* (6,36 triệu giao dịch) bằng bộ công nghệ mã nguồn mở gồm Docker Compose, Apache Kafka (KRaft), PySpark Structured Streaming, MinIO (lưu trữ đối tượng chuẩn S3), Apache Parquet và DuckDB SQL; xây dựng được kịch bản gom tệp nhỏ (*Small Files Compaction*) và bộ đo hiệu năng tự động.
- **Thế mạnh phân công chuyên môn:** Chủ nhiệm Võ Huỳnh Minh Sang vững về kiến trúc Data Lakehouse, Delta Lake, đường ống huấn luyện TensorFlow (`tf.data`) và tổ chức viết báo cáo học thuật; Nguyễn Đình Cường có kinh nghiệm sâu về định dạng cột, cơ chế nén dữ liệu và vận hành Object Storage (MinIO); Châu Quốc Bảo thành thạo tối ưu truy vấn SQL trên động cơ vector hóa (DuckDB, Apache Arrow) và thiết kế kịch bản đo đạc thống kê; Nguyễn Hoàng Long có nền tảng tốt về kỹ thuật đặc trưng chuỗi thời gian, Feature Store và mô hình học máy phát hiện bất thường/gian lận (LightGBM, XGBoost, MLP).

---

## 7. Cán bộ hướng dẫn sinh viên thực hiện đề tài

| Họ và tên | Số ĐTDĐ | Khoa | Chữ ký |
| :--- | :--- | :--- | :-: |
| Vũ Ngọc Thanh Sang | `[Cập nhật SĐT GVHD]` | Công nghệ Thông tin | |

---

## 8. Tình hình nghiên cứu liên quan đến đề tài

### 8.1. Tình hình nghiên cứu ngoài nước

Trong kỷ nguyên Học máy quy mô lớn (*Large-Scale Machine Learning*) và điện toán đám mây, hiệu năng huấn luyện mô hình không còn chỉ phụ thuộc vào kiến trúc mạng nơ-ron hay thuật toán học mà bị chi phối trực tiếp bởi chuỗi hạ tầng quản trị dữ liệu phía sau — từ định dạng lưu trữ vật lý trên kho đối tượng đám mây (*Cloud Object Storage*) đến bộ tăng tốc GPU/TPU. Khảo cứu có hệ thống 05 công trình khoa học tiêu biểu công bố giai đoạn 2020–2023 tại hai diễn đàn hàng đầu thế giới về hệ quản trị cơ sở dữ liệu là **PVLDB** và **ACM SIGMOD** (100% đạt hạng **CORE A\***, lập chỉ mục **Scopus Q1 / Web of Science**) cùng các công trình nền tảng liên quan cho thấy xu hướng tối ưu hóa đang trải dài trên **05 tầng kiến trúc nối tiếp**:

1. **Tầng 1 — Định dạng tệp cột mở và nén nhẹ:** Định dạng phổ biến Apache Parquet ra đời hơn một thập kỷ trước bộc lộ điểm nghẽn bão hòa CPU khi giải nén bằng thuật toán đa dụng nặng (Snappy, Zstd) và nhúng siêu dữ liệu ở phần đuôi tệp (*footer*) trên mạng đám mây 100 Gbps. Công trình **BtrBlocks** (Kuschewski và cộng sự, *ACM SIGMOD 2023*, [1]) giải quyết nút thắt này bằng khung nén đệ quy nhẹ tối đa 3 tầng chuyên biệt theo kiểu dữ liệu (*Pseudodecimal* cho số thực, *Dict + FSST* [7] cho chuỗi, *SIMD-FastPFOR/FastBP128* [11] cho số nguyên), thuật toán chọn lược đồ bằng lấy mẫu 1% (`10 × 64`) và nguyên tắc tách rời siêu dữ liệu (*orthogonal metadata*). Trên tập chuẩn Public BI đọc từ AWS S3, BtrBlocks đạt thông lượng quét $T_c = 86,2\text{ Gbps}$ (nhanh hơn 2,60×–3,48× và rẻ hơn 1,8× so với Parquet + Snappy/Zstd).
2. **Tầng 2 (Trục lõi) — Tầng bảng giao dịch ACID trên Cloud Object Storage:** Các hồ dữ liệu (*Data Lake*) truyền thống thiếu tính toàn vẹn ACID, dễ hỏng dữ liệu khi ghi lỗi giữa chừng và chậm ở thao tác liệt kê tệp (`LIST`). Công trình tiên phong **Delta Lake** (Armbrust và cộng sự, *PVLDB 2020*, [2]; mở rộng định nghĩa *Lakehouse* tại *CIDR 2021*, [14]) giới thiệu nhật ký giao dịch phi máy chủ `_delta_log` (JSON kèm Checkpoint Parquet mỗi 10 giao dịch), cơ chế kiểm soát đồng thời lạc quan (OCC), *Data Skipping*, gom tệp nhỏ (`OPTIMIZE`), phân cụm đa chiều *Z-Order*, *Time Travel* và hợp nhất xử lý *Batch/Streaming* theo kiến trúc *Medallion* (Bronze → Silver → Gold). Trên bài đo chuẩn TPC-DS 1 TB Power Test, Delta Lake nhanh hơn 1,55× so với Spark Parquet (0,93 giờ so với 1,44 giờ) và 4,04× so với Presto (3,76 giờ).
3. **Tầng 3 — Động cơ thực thi truy vấn vector hóa (SIMD):** Khi Delta Lake triệt tiêu phần lớn I/O dư thừa, điểm nghẽn dịch chuyển sang chi phí CPU, bộ thu gom rác (GC) và lỗi rơi nhánh thông dịch của máy ảo JVM trên Apache Spark [6]. Công trình **Photon** (Behm và cộng sự, *ACM SIGMOD 2022 — Industry Best Paper Award*, [3]) xây dựng động cơ thực thi vector hóa viết thuần bằng C++ (SIMD) theo mô hình *Column Batch + Position List* [9, 10], bổ sung cơ chế thích nghi vi mô cấp batch (*Adaptive Join Compaction*, *all-ASCII SIMD*, *Adaptive Shuffle Encoding*) và nhúng trực tiếp vào Executor qua giao diện Zero-copy JNI (chi phí chỉ 0,06%). Photon đạt mức tăng tốc trung bình 4,0× trên TPC-H SF=3000 (đỉnh 23× ở Q1) và thiết lập kỷ lục thế giới TPC-DS 100 TB. Song song với Photon mã nguồn đóng, cộng đồng học thuật và mã nguồn mở phát triển mạnh các động cơ vector hóa C++ như **DuckDB** (Raasveldt & Mühleisen, *SIGMOD 2019*, [15]) cùng chuẩn bộ nhớ cột không sao chép **Apache Arrow**.
4. **Tầng 4 — Kho đặc trưng học máy (Feature Store):** Trong quy trình MLOps, phép ghép theo mốc thời gian (*Point-in-Time / As-of Join*, yêu cầu $t_{\text{feat}} \le t_{\text{obs}}$ để tuyệt đối phòng tránh rò rỉ dữ liệu tương lai — *Data Leakage*) tạo lượng xáo trộn mạng (*shuffle*) khổng lồ và tính toán trùng lặp giữa các vòng huấn luyện. Công trình **FeathrPO** (Liu và cộng sự, *PVLDB 2023*, [4]) tích hợp bộ tối ưu không xâm lấn vào Feature Store mã nguồn mở Feathr gồm: mô hình chi phí nhận biết bố cục dùng *KLL Sketches* (độ chính xác ước lượng 96,84%–99,73%, vượt trội Spark 89,61%–92,19%), cơ chế tái sử dụng tính toán phần chênh lệch (*delta*) kết hợp rút gọn *Semijoin*, và bộ chọn bố cục phân vùng thời gian bằng Quy hoạch Nguyên Nhị phân (BIP, giải trong 6–7 giây bằng Google OR-Tools). Trên bộ chuẩn *TPCx-AI* [16] bài toán phát hiện gian lận tài chính (`UC10`), FeathrPO đạt tăng tốc tới 3,00×.
5. **Tầng 5 — Đường ống nạp dữ liệu huấn luyện ML:** Khảo sát trên hàng triệu tác vụ huấn luyện thực tế tại Google trong công trình **tf.data** (Murray và cộng sự, *PVLDB 2021*, [5]) chỉ ra tới 30% tổng thời gian tính toán bị tiêu tốn cho đường ống đầu vào (*input pipeline*), và 75% tác vụ có dung lượng sau tiền xử lý nhỏ hơn dữ liệu thô đọc qua mạng. Hệ thống `tf.data` kết hợp song song hóa phần mềm (`interleave`, `map`, `prefetch`), tối ưu hóa đồ thị tĩnh Grappler (*operator fusion*, *map vectorization*) và cơ chế tự tinh chỉnh động `AUTOTUNE` dựa trên mô hình hàng đợi M/M/1/k cùng Gradient Descent. Trên bộ chuẩn *MLPerf* [12] (8×TPUv3), `tf.data` rút ngắn thời gian hội tụ đầu-cuối trung bình 7,0× (đỉnh 21,0× với ResNet-50 và 22,0× với SSD), bám sát cấu hình chuyên gia chỉnh tay trong phạm vi dưới 1%.

| Tầng kiến trúc | Công trình tiêu biểu (2020–2023) | Nút thắt giải quyết | Kết quả định lượng nổi bật | Hạn chế còn tồn tại |
| :--- | :--- | :--- | :--- | :--- |
| **Tầng 1:** Tệp cột mở | **BtrBlocks** (SIGMOD 2023) [1] | Parquet giải nén chậm trên mạng 100 Gbps | $T_c = 86,2\text{ Gbps}$ (2,6×–3,5× Parquet); rẻ hơn 1,8× | Rào cản tương thích hệ sinh thái Parquet/Delta; chưa đo trong SQL engine |
| **Tầng 2:** Bảng ACID | **Delta Lake** (PVLDB 2020) [2] | Object Store thiếu ACID, tệp nhỏ, LIST chậm | Nhanh 1,55× Spark Parquet, 4,04× Presto (TPC-DS 1 TB) | Phụ thuộc Parquet cũ; xung đột OCC khi ghi nhỏ tần suất cao |
| **Tầng 3:** Thực thi SQL | **Photon** (SIGMOD 2022) [3] | Chi phí CPU/JVM & GC của Spark SQL | TB 4,0× TPC-H (đỉnh 23× Q1); kỷ lục TPC-DS 100 TB | Mã nguồn đóng độc quyền Databricks; fallback về JVM với Python UDF |
| **Tầng 4:** Feature Store | **FeathrPO** (PVLDB 2023) [4] | PIT Join chậm, shuffle lớn, tính lặp đặc trưng | Tăng tốc 1,4×–3,00× (`TPCx-AI UC10`); KLL đạt 99,7% | Chỉ can thiệp tầng logic Spark JVM; vật chất hóa còn cấu hình thủ công |
| **Tầng 5:** ML Input Pipeline | **tf.data** (PVLDB 2021) [5] | Nghẽn CPU tiền xử lý làm GPU/TPU nhàn rỗi | Tăng tốc hội tụ 7,0× TB (đỉnh 22×); `AUTOTUNE` ≤ 1% | Thiếu đẩy lọc/chiếu xuống tầng lưu trữ; chưa chia sẻ cache liên tác vụ |

![Hình 1: Kiến trúc khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_1_OpenML_LakeOpt_Arch.png>)

![Hình 2: Tổng hợp đối chiếu định lượng hiệu quả cải thiện từ 05 công trình nền tảng](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_3_TongHop_5Tang.png>)

### 8.2. Tình hình nghiên cứu trong nước

Tại Việt Nam, cùng với Chương trình Chuyển đổi số Quốc gia và sự phát triển bùng nổ của thanh toán không dùng tiền mặt, ví điện tử và ngân hàng số, nhu cầu xử lý dữ liệu giao dịch tài chính quy mô lớn phục vụ phát hiện gian lận và quản trị rủi ro ngày càng cấp thiết. Tuy nhiên, rà soát các nghiên cứu công bố tại các hội nghị chuyên ngành trong nước (như FAIR, RIVF, NICS) và các hệ thống triển khai thực tế tại doanh nghiệp cho thấy bức tranh nghiên cứu hiện vẫn phân tách thành hai mảng rời rạc:

- **Nhóm nghiên cứu thuật toán học máy/học sâu:** Tập trung cải tiến độ chính xác phân loại gian lận tài chính (xử lý mất cân bằng dữ liệu bằng SMOTE, cây tăng cường XGBoost/LightGBM, mạng nơ-ron đồ thị GNN) nhưng chủ yếu thực nghiệm trên tệp CSV tĩnh dung lượng nhỏ, bỏ qua hoàn toàn bài toán quản trị dữ liệu giao dịch ACID, phân vùng lưu trữ và nguy cơ rò rỉ dữ liệu chuỗi thời gian (*Data Leakage*) trong đường ống sản xuất.
- **Nhóm triển khai hạ tầng Dữ liệu lớn:** Tập trung dựng cụm thu thập – lưu trữ truyền thống (Kafka, Hadoop/Spark, MinIO) phục vụ báo cáo thống kê BI cơ bản, chưa tích hợp đồng bộ lớp Feature Store chống rò rỉ dữ liệu và chưa tối ưu hóa xuyên tầng cho khâu nạp dữ liệu huấn luyện mô hình học máy lặp lại.
- **Khoảng trống tại môi trường đào tạo và SMEs trong nước:** Rất thiếu các nghiên cứu xây dựng một kiến trúc tham chiếu **100% mã nguồn mở**, gọn nhẹ, có thể chạy và kiểm chứng định lượng tái lập được trên máy chủ cấu hình vừa phải tại phòng thí nghiệm đại học hoặc doanh nghiệp vừa và nhỏ Việt Nam.

### 8.3. Đánh giá kết quả đạt được và xác định các tồn tại, hạn chế cốt lõi

Từ phân tích tổng quan trong và ngoài nước, có thể khẳng định 05 công trình ngoài nước đã giải quyết rất thành công từng điểm nghẽn cục bộ trong ranh giới riêng của mỗi tầng, nhưng khi đặt trong bài toán vận hành một đường ống học máy đầu-cuối hoàn chỉnh, **04 tồn tại và khoảng trống nghiên cứu lớn** vẫn còn bỏ ngỏ:

1. **Thiếu cơ chế tối ưu hóa và truyền gợi ý ngữ nghĩa xuyên tầng (*Lack of Cross-layer Semantic Optimization*):** Tầng học máy (`tf.data`) và tầng đặc trưng (`FeathrPO`) chưa truyền ngược thông tin về tập cột thực dùng, khóa thực thể và cửa sổ thời gian xuống tầng bảng `Delta Lake` (cấu hình phân vùng, Z-Order, lọc sớm) và tầng tệp cột, dẫn tới lãng phí băng thông đọc dữ liệu thừa (75% tác vụ ML giảm dung lượng sau tiền xử lý [5]).
2. **Rào cản mã nguồn đóng và nút thắt sao chép bộ nhớ C++ ↔ Python:** Động cơ `Photon` [3] là sản phẩm thương mại độc quyền không thể tái lập độc lập; `BtrBlocks` [1] chưa tương thích trực tiếp với hệ sinh thái Delta Lake; đồng thời việc luân chuyển bảng đặc trưng từ JVM Spark sang môi trường Python ML vẫn chịu chi phí tuần tự hóa lớn do thiếu chuẩn trao đổi bộ nhớ cột không sao chép (*Zero-copy* như Apache Arrow).
3. **Tính toán trùng lặp giữa các vòng thử nghiệm mô hình:** Trong thực tế phát hiện gian lận tài chính, kỹ sư ML thường chạy hàng chục lượt huấn luyện và dò siêu tham số (*hyperparameter tuning*) trên cùng một lát cắt thời gian, nhưng nếu thiếu cơ chế tái sử dụng phép ghép *Point-in-Time Join* kết hợp bộ nhớ đệm chia sẻ liên tác vụ (*cross-job caching*), toàn bộ chi phí đọc S3 và ghép bảng bị lặp lại vô ích.
4. **Thiếu giao thức và bộ chuẩn kiểm chứng đầu-cuối thống nhất:** Năm công trình đo đạc trên 05 bộ dữ liệu, cấu hình phần cứng và mốc đối chứng `1,0×` hoàn toàn tách biệt (Public BI, TPC-DS, TPC-H, TPCx-AI, MLPerf). Theo Định luật Amdahl, không thể cộng hoặc nhân các hệ số tăng tốc rời rạc này để dự đoán tốc độ đầu-cuối; cộng đồng đang thiếu một **Giao thức kiểm chứng tăng dần 5 bước (*Ablation Benchmark*)** chạy trên cùng một hạ tầng và cùng một bài toán học máy thực tế.

### 8.4. Thống kê và danh mục tài liệu tham khảo đã sử dụng

Tổng số tài liệu tham khảo cốt lõi sử dụng trong xây dựng thuyết minh là **16 tài liệu** (gồm 05 công trình nền tảng PVLDB/ACM SIGMOD 2020–2023 và 11 công trình quốc tế liên quan về Lakehouse, động cơ vector hóa DuckDB, nén chuỗi/số nguyên, chuẩn benchmark MLPerf/TPCx-AI và bộ dữ liệu gian lận tài chính PaySim):

1. M. Kuschewski, D. Sauerwein, A. Alhomssi, and V. Leis, "BtrBlocks: Efficient Columnar Compression for Data Lakes," *Proc. ACM Manag. Data (PACMMOD)*, vol. 1, no. 2, Art. 118, pp. 118:1–118:26, Jun. 2023, doi: `10.1145/3589263`.
2. M. Armbrust, T. Das, L. Sun, B. Yavuz, S. Zhu, M. Murthy, et al., "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores," *Proc. VLDB Endow.*, vol. 13, no. 12, pp. 3411–3424, Aug. 2020, doi: `10.14778/3415478.3415560`.
3. A. Behm, S. Palkar, U. Agarwal, T. Armstrong, D. Cashman, A. Dave, et al., "Photon: A Fast Query Engine for Lakehouse Systems," in *Proc. 2022 ACM SIGMOD Int. Conf. Management of Data (SIGMOD '22)*, Philadelphia, PA, USA, Jun. 2022, pp. 2326–2339, doi: `10.1145/3514221.3526054`.
4. R. Liu, K. Park, F. Psallidas, X. Zhu, R. Sen, M. Interlandi, et al., "Optimizing Data Pipelines for Machine Learning in Feature Stores," *Proc. VLDB Endow.*, vol. 16, no. 13, pp. 4230–4239, Aug. 2023, doi: `10.14778/3625054.3625060`.
5. D. G. Murray, J. Šimša, A. Klimovic, and I. Indyk, "tf.data: A Machine Learning Data Processing Framework," *Proc. VLDB Endow.*, vol. 14, no. 12, pp. 2945–2958, Aug. 2021, doi: `10.14778/3476311.3476374`.
6. M. Armbrust, R. S. Xin, C. Lian, Y. Huai, D. Liu, J. K. Bradley, et al., "Spark SQL: Relational Data Processing in Spark," in *Proc. 2015 ACM SIGMOD Int. Conf. Management of Data*, Melbourne, Australia, May 2015, pp. 1383–1394, doi: `10.1145/2723372.2742797`.
7. P. A. Boncz, T. Neumann, and V. Leis, "FSST: Fast Random Access String Compression," *Proc. VLDB Endow.*, vol. 13, no. 11, pp. 2649–2661, Jul. 2020.
8. D. Abadi, P. A. Boncz, S. Harizopoulos, S. Idreos, and S. Madden, "The Design and Implementation of Modern Column-Oriented Database Systems," *Foundations and Trends in Databases*, vol. 5, no. 3, pp. 197–280, 2013.
9. P. A. Boncz, M. Zukowski, and N. Nes, "MonetDB/X100: Hyper-Pipelining Query Execution," in *Proc. 2nd Biennial Conf. Innovative Data Systems Research (CIDR)*, Asilomar, CA, USA, Jan. 2005, pp. 225–237.
10. T. Kersten, V. Leis, A. Kemper, T. Neumann, A. Pavlo, and P. Boncz, "Everything You Always Wanted to Know About Compiled and Vectorized Queries But Were Afraid to Ask," *Proc. VLDB Endow.*, vol. 11, no. 13, pp. 2209–2222, Sep. 2018, doi: `10.14778/3275366.3275370`.
11. D. Lemire and L. Boytsov, "Decoding billions of integers per second through vectorization," *Software: Practice and Experience*, vol. 45, no. 1, pp. 1–29, 2015.
12. P. Mattson, C. Cheng, G. Diamos, C. Coleman, P. Micikevicius, D. Patterson, et al., "MLPerf Training Benchmark," in *Proc. Machine Learning and Systems (MLSys)*, vol. 2, pp. 336–349, 2020.
13. M. Abadi, P. Barham, J. Chen, Z. Chen, A. Davis, J. Dean, et al., "TensorFlow: A System for Large-Scale Machine Learning," in *Proc. 12th USENIX Symp. Operating Systems Design and Implementation (OSDI)*, 2016, pp. 265–283.
14. M. Armbrust, A. Ghodsi, R. Xin, and M. Zaharia, "Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics," in *Proc. 11th Conf. Innovative Data Systems Research (CIDR)*, Jan. 2021.
15. M. Raasveldt and H. Mühleisen, "DuckDB: An Embeddable Analytical Database," in *Proc. 2019 ACM SIGMOD Int. Conf. Management of Data (SIGMOD '19)*, Amsterdam, Netherlands, Jun. 2019, pp. 1981–1984, doi: `10.1145/3299869.3320212`.
16. E. A. Lopez-Rojas, A. Elmir, and S. Axelsson, "PaySim: A Financial Mobile Money Simulator for Fraud Detection," in *Proc. 28th European Modeling and Simulation Symposium (EMSS)*, Larnaca, Cyprus, Sep. 2016, pp. 249–255; và C. Bruecke et al., "TPCx-AI — An Industry Standard Benchmark for Artificial Intelligence and Machine Learning Systems," *Proc. VLDB Endow.*, vol. 15, no. 12, pp. 3646–3658, 2022.

---

## 9. Tính cấp thiết của đề tài

Từ 04 tồn tại và khoảng trống nghiên cứu đã nhận diện ở Mục 8, có thể thấy việc xây dựng một đường ống dữ liệu học máy vừa nhanh, vừa đảm bảo tính toàn vẹn giao dịch, vừa không bị rò rỉ dữ liệu thời gian (*Data Leakage*) mà vẫn hoàn toàn dựa trên công nghệ mã nguồn mở là yêu cầu bức thiết trong thực tiễn khoa học dữ liệu hiện đại. Đặc biệt trong lĩnh vực **phát hiện gian lận giao dịch tài chính** — nơi dữ liệu phát sinh liên tục hàng triệu bản ghi, tỷ lệ gian lận cực thấp (~0,13%) và đặc trưng lịch sử tài khoản biến đổi theo từng khung giờ — bất kỳ sự tách rời nào giữa tầng lưu trữ bảng, tầng tính đặc trưng và tầng huấn luyện đều dẫn tới độ trễ cao, chi phí tài nguyên lớn hoặc sai lệch đánh giá mô hình nghiêm trọng.

**Hướng giải quyết vấn đề của đề tài:** Thay vì chỉ dừng lại ở khảo cứu lý thuyết 5 bài báo đơn lẻ hay sử dụng các nền tảng thương mại đóng, đề tài đề xuất thiết kế và hiện thực hóa **Khung tối ưu hóa xuyên tầng mã nguồn mở (`OpenML-LakeOpt`)** liên kết trọn vẹn 5 tầng: (1) Tối ưu định dạng lưu trữ cột và đẩy phép chiếu/lọc sớm trên MinIO S3; (2) Quản trị bảng giao dịch ACID, phân vùng thời gian và phân cụm Z-Order bằng Delta Lake; (3) Thay thế vai trò thực thi vector hóa C++/SIMD của Photon bằng động cơ mã nguồn mở **DuckDB** kết nối không sao chép qua **Apache Arrow**; (4) Xây dựng lớp Feature Store thực thi *Point-in-Time Join* áp dụng rút gọn *Semijoin*, ước lượng phân vị và tái sử dụng bảng đặc trưng delta theo nguyên lý FeathrPO; và (5) Kết nối trực tiếp vào đường ống nạp huấn luyện `tf.data` có `AUTOTUNE` cùng bộ nhớ đệm chia sẻ liên tác vụ. Toàn bộ khung giải pháp được kiểm chứng khách quan bằng **Giao thức kiểm chứng đầu-cuối 5 bước tăng dần** trên hai tập dữ liệu tài chính quy mô lớn (*PaySim* 6,36 triệu giao dịch và chuẩn *TPCx-AI UC10*).

**Đóng góp mới và ý nghĩa của đề tài:**
- **Đối với ngành Khoa học Máy tính và Kỹ thuật Dữ liệu:** Cung cấp một cơ chế truyền gợi ý ngữ nghĩa xuyên tầng cụ thể (kết nối đặc tả đặc trưng ML trực tiếp xuống bố cục vật lý Lakehouse và trao đổi Arrow Zero-copy) kèm giao thức thực nghiệm đối chứng tăng dần (*5-Step Ablation Protocol*) tách bạch *cold/warm cache*, giúp định lượng chính xác mức đóng góp thực sự của từng tầng tối ưu dưới tác động của Định luật Amdahl.
- **Đối với tổ chức chủ trì (Trường Đại học Sài Gòn – Khoa Công nghệ Thông tin):** Hình thành một bộ học liệu thực nghiệm và nền tảng nguyên mẫu Lakehouse–MLOps mã nguồn mở đóng gói bằng Docker, chạy trực tiếp được trên hạ tầng máy tính phòng thực hành của Khoa để phục vụ giảng dạy, đồ án và nghiên cứu các môn *Nhập môn Dữ liệu lớn*, *Học máy* và *Phương pháp NCKH*.
- **Đối với xã hội và doanh nghiệp:** Đưa ra bản thiết kế tham chiếu không lệ thuộc nhà cung cấp độc quyền (*no vendor lock-in*), hỗ trợ các doanh nghiệp vừa và nhỏ, tổ chức Fintech/ngân hàng tại Việt Nam rút ngắn chu kỳ huấn luyện mô hình chống gian lận tài chính và tối ưu chi phí hạ tầng lưu trữ – tính toán.

---

## 10. Mục tiêu đề tài

### 10.1. Mục tiêu chung

Xây dựng, tích hợp và đánh giá thực nghiệm một **khung tối ưu hóa xuyên tầng mã nguồn mở (`OpenML-LakeOpt`)** cho đường ống dữ liệu học máy trên nền tảng Data Lakehouse 5 tầng, kết hợp thiết lập **bộ kiểm chứng hiệu năng đầu-cuối** ứng dụng cho bài toán **phát hiện gian lận giao dịch tài chính**, nhằm giảm mạnh độ trễ chuẩn bị và nạp dữ liệu huấn luyện, triệt tiêu hoàn toàn hiện tượng rò rỉ dữ liệu chuỗi thời gian (*Data Leakage*) và cung cấp nền tảng tái lập mở cho nghiên cứu – đào tạo.

### 10.2. Các mục tiêu cụ thể

1. **Mục tiêu cụ thể 1 (MT1 — Thiết kế kiến trúc 5 tầng mở và cơ chế tối ưu xuyên tầng):** Xây dựng kiến trúc tích hợp 5 tầng hoàn toàn mã nguồn mở trên hạ tầng lưu trữ đối tượng chuẩn S3 (MinIO), thiết kế giao thức truyền gợi ý ngữ nghĩa xuyên tầng (*Cross-layer Semantic Hinting*) tự động đồng bộ danh sách cột thực dùng, khóa thực thể và cửa sổ thời gian từ lớp ML/Feature Store xuống cấu hình phân vùng, gom tệp nhỏ, Z-Order của Delta Lake và đọc cắt cột/lọc sớm qua chuẩn bộ nhớ không sao chép Apache Arrow + DuckDB.
2. **Mục tiêu cụ thể 2 (MT2 — Xây dựng lớp Feature Store chống rò rỉ dữ liệu và đường ống nạp ML tối ưu):** Cài đặt thuật toán ghép đặc trưng theo mốc thời gian (*Point-in-Time Join*) có rút gọn *Semijoin*, kiểm tra phân bố thời gian và cơ chế tái sử dụng đặc trưng đã vật chất hóa (theo nguyên lý FeathrPO), nối trực tiếp với đường ống huấn luyện `tf.data` (`AUTOTUNE`, `prefetch` và bộ nhớ đệm chia sẻ giữa các lượt dò siêu tham số), đảm bảo **0% rò rỉ dữ liệu tương lai** và đạt mục tiêu rút ngắn tối thiểu **40%–60%** tổng thời gian tạo và nạp tập huấn luyện so với đường ống cơ sở (Spark + Parquet tuần tự không tối ưu).
3. **Mục tiêu cụ thể 3 (MT3 — Thiết lập bộ kiểm chứng đầu-cuối 5 bước tăng dần trên dữ liệu tài chính):** Thiết kế và tự động hóa giao thức kiểm chứng tăng dần (*5-Step Ablation Benchmark*) trên cùng môi trường phần cứng đối với hai tập dữ liệu phát hiện gian lận tài chính (**PaySim** 6,36 triệu giao dịch và **TPCx-AI UC10** ở các mức quy mô SF1–SF10); định lượng đầy đủ tốc độ thực thi (Trung vị, P95), thông lượng I/O, tỷ lệ nén, tài nguyên CPU/RAM và chất lượng mô hình học máy (**PR-AUC, ROC-AUC, F1-Score**) để kiểm chứng đánh đổi liên tầng.
4. **Mục tiêu cụ thể 4 (MT4 — Đóng gói sản phẩm khoa học mở và đề xuất lộ trình phát triển):** Hoàn thiện bộ mã nguồn mở đóng gói bằng Docker (tái lập 100% quy trình thực nghiệm và biểu đồ kết quả), công bố ít nhất **01 bài báo khoa học** cấp Trường/Quốc gia và xây dựng bộ khuyến nghị cấu hình cùng lộ trình phát triển hướng tới *AI-Ready Lakehouse*.

---

## 11. Đối tượng và phạm vi nghiên cứu

### 11.1. Đối tượng nghiên cứu

- Kiến trúc tích hợp 5 tầng và các cơ chế tương tác, tối ưu hóa xuyên tầng trong đường ống dữ liệu học máy trên nền tảng Data Lakehouse đám mây (định dạng lưu trữ cột, quản trị bảng giao dịch ACID, động cơ thực thi vector hóa, ghép đặc trưng *Point-in-Time Join* và đường ống nạp dữ liệu huấn luyện).
- Giao thức đánh giá hiệu năng đầu-cuối và các sự đánh đổi kỹ thuật (*trade-offs*) giữa tốc độ I/O, chi phí lưu trữ, mức sử dụng CPU/RAM và độ chính xác mô hình học máy trên bài toán phát hiện gian lận giao dịch tài chính.

### 11.2. Phạm vi nghiên cứu

- **Phạm vi công nghệ (100% mã nguồn mở, tái lập hoàn toàn):** Kho lưu trữ đối tượng tương thích S3 (**MinIO**); định dạng cột nén (**Apache Parquet** với các cấu hình Zstd/Snappy/Dictionary/RLE và mô phỏng đánh giá nguyên lý nén nhẹ/tách siêu dữ liệu từ BtrBlocks); tầng bảng giao dịch ACID (**Delta Lake**); động cơ truy vấn vector hóa C++/SIMD (**DuckDB** kết hợp **Apache Arrow Zero-copy**, đối chứng trực tiếp với **Apache Spark** làm mốc nền); mô-đun Feature Store tối ưu PIT Join (viết bằng Python/SQL áp dụng nguyên lý FeathrPO); đường ống nạp huấn luyện (**TensorFlow `tf.data`**) và mô hình phát hiện gian lận (**LightGBM / XGBoost / Mạng MLP**).
- **Phạm vi dữ liệu:** Tập trung vào dữ liệu bảng chuỗi thời gian tài chính quy mô lớn gồm bộ dữ liệu thực nghiệm **PaySim** (6.362.620 giao dịch, ~493 MB) và bộ dữ liệu chuẩn **TPCx-AI UC10** (mức quy mô SF1, SF3, SF10 phù hợp phần cứng thí nghiệm). Đề tài giới hạn ở dữ liệu bảng có cấu trúc và chuỗi thời gian giao dịch; chưa đi sâu vào xử lý video/âm thanh thô hoặc huấn luyện mô hình ngôn ngữ lớn (LLM) trên cụm đa trăm GPU.
- **Phạm vi không gian và thời gian:** Triển khai, đo đạc và đánh giá trên môi trường cụm container giả lập phân tán (Docker) và máy chủ thí nghiệm tại Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn trong thời gian **08 tháng**.

---

## 12. Phương pháp nghiên cứu

### 12.1. Cách tiếp cận nghiên cứu

Đề tài kết hợp chặt chẽ ba cách tiếp cận khoa học:
1. **Tiếp cận hệ thống phân tầng (Layered Systems Approach):** Phân rã đường ống dữ liệu ML thành 05 tầng độc lập về chức năng nhưng liên kết chặt về dòng dữ liệu để theo dõi sự dịch chuyển nút thắt hiệu năng (từ I/O → CPU/JVM → Shuffle PIT Join → Input Pipeline) theo Định luật Amdahl.
2. **Tiếp cận nghiên cứu thực nghiệm đối chứng tăng dần (Experimental Ablation Research):** Xây dựng một hệ quy chiếu thống nhất (cùng phần cứng, cùng tập dữ liệu, cùng truy vấn đặc trưng và cùng mô hình ML), lần lượt kích hoạt từng tầng tối ưu để cô lập và đo lường chính xác phần đóng góp thực tế của từng kỹ thuật.
3. **Tiếp cận khoa học tái lập mở (Reproducible Research):** Toàn bộ hạ tầng, kịch bản sinh/nạp dữ liệu, tập lệnh benchmark và mã vẽ biểu đồ được quản lý phiên bản và đóng gói qua Docker Compose để bất kỳ nhà nghiên cứu nào cũng có thể kiểm chứng lại kết quả.

### 12.2. Nguồn dữ liệu, quy trình thu thập và chọn mẫu

- **Nguồn dữ liệu lý thuyết (Thứ cấp):** Khai thác từ các thư viện số uy tín (ACM Digital Library, VLDB Endowment, IEEE Xplore, Scopus, Web of Science) theo tiêu chí bài báo lõi đạt chuẩn Q1/CORE A\* giai đoạn 2020–2026.
- **Nguồn dữ liệu thực nghiệm (Sơ cấp):**
  - *Tập dữ liệu 1 — PaySim Synthetic Financial Dataset* [16]: Tải từ kho dữ liệu học thuật công khai Kaggle (`6.362.620` giao dịch, `11` thuộc tính gốc, `743` bước thời gian tương ứng 30 ngày, tỷ lệ nhãn gian lận `0,129%`). Nhóm mở rộng sinh thêm bảng lịch sử đặc trưng tài khoản (tổng giá trị giao dịch, tần suất, tỷ lệ rút tiền theo cửa sổ trượt 1 giờ, 24 giờ, 7 ngày) nhằm tạo bài toán *Point-in-Time Join* đa bảng sát thực tế ngân hàng.
  - *Tập dữ liệu 2 — TPCx-AI Use Case 10 (Fraud Detection)* [16]: Sinh bằng bộ sinh chuẩn ở ba ngưỡng quy mô tăng dần (`SF1`, `SF3`, `SF10`) để kiểm định khả năng mở rộng (*scalability*) khi kích thước bảng đặc trưng vượt xa bảng nhãn.
- **Quy trình chọn mẫu và tách tập huấn luyện:** Áp dụng nghiêm ngặt phương pháp **chọn mẫu phân tầng theo trục thời gian (*Temporal Split*)** theo tỷ lệ `70%` Huấn luyện (ngày 1–21) – `15%` Kiểm định (ngày 22–25) – `15%` Kiểm thử (ngày 26–30), đảm bảo tuyệt đối điều kiện nhân quả thời gian $t_{\text{feat}} \le t_{\text{obs}}$ nhằm ngăn chặn 100% lỗi rò rỉ dữ liệu tương lai (*Data Leakage*).

### 12.3. Thiết kế kịch bản thực nghiệm và phương pháp thu thập, phân tích số liệu

Đề tài triển khai **Giao thức Kiểm chứng Đầu-Cuối 5 Bước Tăng dần (6 cấu hình đối chứng)** trên cùng một cụm phần cứng cố định:

| Cấu hình | Thành phần kích hoạt | Mục tiêu đo đạc / Giả thuyết kiểm chứng |
| :-: | :--- | :--- |
| **B0** *(Baseline)* | Spark + tệp CSV/Parquet cơ sở, PIT Join trực tiếp không lọc, nạp dữ liệu Python tuần tự | Thiết lập mốc hiệu năng cơ sở (`1,0×`) cho toàn bộ đường ống chưa tối ưu. |
| **S1** *(Tầng 1)* | Tối ưu định dạng cột (Parquet Zstd/Snappy/Dictionary/RLE) + Đẩy phép chiếu & lọc sớm (*Projection/Predicate Pushdown*) | Đo mức giảm dung lượng đĩa, giảm lượng byte đọc qua mạng MinIO S3 và tốc độ giải nén. |
| **S2** *(+ Tầng 2)* | Chuyển sang bảng **Delta Lake** (`_delta_log`, phân vùng theo ngày/loại giao dịch, `OPTIMIZE` gom tệp nhỏ + **Z-Order**) | Đo tỷ lệ tệp bỏ qua (*Data Skipping*), tốc độ quét lát cắt thời gian và tính toàn vẹn ACID/Time Travel. |
| **S3** *(+ Tầng 3)* | Bật động cơ vector hóa C++/SIMD **DuckDB** đọc trực tiếp Delta Lake & xuất **Apache Arrow Zero-copy** | Đo mức cắt giảm chi phí CPU/JVM và chi phí sao chép bộ nhớ giữa động cơ SQL và Python. |
| **S4** *(+ Tầng 4)* | Kích hoạt lớp **Feature Store PIT Join** tối ưu (*Semijoin Reduction* theo `[min_ts, max_ts]` + tái sử dụng đặc trưng delta) | Đo mức giảm thời gian phép ghép chuỗi thời gian, lượng shuffle và kiểm chứng 0% rò rỉ dữ liệu. |
| **S5** *(+ Tầng 5)* | Kích hoạt trọn vẹn đường ống **`tf.data`** (`interleave`, `map` song song, `prefetch`, `AUTOTUNE`) + bộ nhớ đệm chia sẻ liên tác vụ | Đo tốc độ nạp dữ liệu huấn luyện (samples/giây), mức tận dụng CPU/GPU và thời gian hoàn tất 10 lượt dò siêu tham số. |

- **Quy trình thu thập số liệu:** Mỗi cấu hình thực nghiệm được chạy lặp lại tối thiểu **05 lần độc lập**, tách bạch hoàn toàn hai chế độ **Cold Cache** (xóa bộ nhớ đệm trang hệ điều hành trước mỗi lượt chạy) và **Warm Cache**. Các thông số thời gian thực thi, lưu lượng đọc/ghi MinIO S3, đỉnh bộ nhớ RAM và tỷ lệ sử dụng CPU được ghi nhận tự động bằng script Python (`time.perf_counter`, `psutil`, `tracemalloc`).
- **Phương pháp phân tích số liệu:**
  - Thống kê mô tả bằng **Trung vị (Median)**, **Phân vị thứ 95 (P95)** và **Khoảng tứ phân vị (IQR)** để loại bỏ sai lệch do nhiễu ngoại lai I/O.
  - Tính **Hệ số tăng tốc** ($\text{Speedup} = T_{\text{B0}} / T_{S_k}$) và **Tỷ lệ thời gian tiết kiệm** ($\% \text{Time Saved} = (1 - 1/\text{Speedup}) \times 100\%$).
  - Sử dụng kiểm định thống kê phi tham số (*Wilcoxon / Mann-Whitney U*, mức ý nghĩa $\alpha = 0,05$) để xác nhận sự khác biệt hiệu năng giữa các cấu hình có ý nghĩa thống kê.
  - Đánh giá đối chứng chất lượng mô hình phát hiện gian lận bằng **PR-AUC** (chỉ số ưu tiên hàng đầu cho bài toán mất cân bằng lớp nghiêm trọng), **ROC-AUC** và **F1-Score** nhằm chứng minh các bước tối ưu hạ tầng giữ nguyên tính đúng đắn học máy.

### 12.4. Lý giải việc lựa chọn phương pháp

Việc lựa chọn phương pháp **thực nghiệm đối chứng tăng dần (*ablation*) trên bộ công nghệ 100% mã nguồn mở** gắn với bài toán gian lận tài chính giải quyết đồng thời hai rào cản lớn của nghiên cứu sinh viên: (i) khắc phục triệt để hạn chế "chỉ mô tả tổng quan lý thuyết" hoặc "so sánh khập khiễng giữa các benchmark khác nhau"; và (ii) đảm bảo tính khả thi, chi phí thấp và tính minh bạch khoa học cao (khác với việc phụ thuộc vào nền tảng thương mại đóng như Databricks Photon).

---

## 13. Nội dung nghiên cứu và tiến độ thực hiện

### 13.1. Nội dung nghiên cứu (gắn với các mục tiêu cụ thể)

- **Nội dung 1 — Hoàn thiện tổng quan và thiết kế kiến trúc khung tối ưu xuyên tầng `OpenML-LakeOpt` *(Gắn với MT1)*:**
  - Tổng hợp, cập nhật tài liệu trong và ngoài nước về Data Lakehouse, định dạng cột, động cơ vector hóa, Feature Store và đường ống nạp ML.
  - Thiết kế chi tiết kiến trúc 5 tầng mã nguồn mở, đặc tả giao thức truyền gợi ý ngữ nghĩa xuyên tầng (*Semantic Hint Specification*: cột thực dùng, khóa tài khoản, cửa sổ thời gian) và thiết kế lược đồ Medallion (Bronze → Silver → Gold) trên MinIO S3.
- **Nội dung 2 — Hiện thực hóa tầng lưu trữ cột, bảng Delta Lake và động cơ vector hóa Zero-copy *(Gắn với MT1 & MT2)*:**
  - Triển khai hạ tầng container Docker (MinIO, Delta Lake, PySpark, DuckDB, Apache Arrow).
  - Cài đặt quy trình nạp dữ liệu PaySim & TPCx-AI UC10, khảo sát các chiến lược nén cột (Zstd, Snappy, Dictionary, RLE), cấu hình phân vùng thời gian, gom tệp nhỏ (`OPTIMIZE`), phân cụm Z-Order và luồng đọc trực tiếp qua DuckDB → Arrow Zero-copy.
- **Nội dung 3 — Xây dựng lớp Feature Store tối ưu *Point-in-Time Join* và đường ống nạp `tf.data` chia sẻ *(Gắn với MT2)*:**
  - Thiết kế và cài đặt mô-đun *Point-in-Time Join* đa bảng tích hợp rút gọn *Semijoin* theo khoảng thời gian, kiểm tra phân bố phân vị và cơ chế tái sử dụng tập đặc trưng đã vật chất hóa kèm bộ kiểm thử tự động phát hiện rò rỉ dữ liệu (*Data Leakage Unit Tests*).
  - Xây dựng đường ống nạp huấn luyện `tf.data` bật song song hóa, `AUTOTUNE`, `prefetch` và cơ chế bộ nhớ đệm chia sẻ giữa nhiều lượt huấn luyện / dò siêu tham số cho các mô hình phát hiện gian lận (LightGBM, XGBoost, MLP).
- **Nội dung 4 — Triển khai Bộ kiểm chứng đầu-cuối 5 bước tăng dần và phân tích đánh đổi *(Gắn với MT3)*:**
  - Thực thi tự động 06 cấu hình đối chứng (`B0`, `S1`–`S5`) ở cả hai trạng thái Cold/Warm Cache trên PaySim (6,36M giao dịch) và TPCx-AI UC10 (`SF1`, `SF3`, `SF10`).
  - Phân tích thống kê (Median, P95, kiểm định phi tham số), trực quan hóa hiệu năng từng tầng, đối chiếu chất lượng mô hình phát hiện gian lận (PR-AUC, F1-Score) và tổng kết các sự đánh đổi liên tầng (*trade-offs*).
- **Nội dung 5 — Đóng gói sản phẩm mở, viết báo cáo tổng kết và công bố khoa học *(Gắn với MT4)*:**
  - Đóng gói hoàn chỉnh kho mã nguồn mở `OpenML-LakeOpt` + tài liệu tái lập thực nghiệm.
  - Viết báo cáo tổng kết đề tài NCKHSV, biên soạn và gửi đăng **01 bài báo khoa học** cùng đề xuất lộ trình ứng dụng – phát triển.

### 13.2. Tiến độ thực hiện

| STT | Công việc chủ yếu | Thời gian *(bắt đầu – kết thúc)* | Người thực hiện |
| :-: | :--- | :---: | :--- |
| 1 | Hoàn thiện tổng quan tài liệu trong và ngoài nước; thiết kế kiến trúc chi tiết khung `OpenML-LakeOpt` và giao thức truyền gợi ý ngữ nghĩa xuyên tầng. | Tháng 12/2026 – Tháng 01/2027 *(Tháng 1–2)* | Võ Huỳnh Minh Sang *(chủ trì)* và cả nhóm |
| 2 | Dựng hạ tầng Docker mã nguồn mở (MinIO, Delta Lake, Spark, DuckDB, Arrow); thu thập, chuẩn hóa bộ dữ liệu PaySim (6,36M dòng) & sinh TPCx-AI UC10; thử nghiệm Tầng 1–2 (nén cột, phân vùng, Z-Order). | Tháng 01/2027 – Tháng 02/2027 *(Tháng 2–3)* | Nguyễn Đình Cường, Võ Huỳnh Minh Sang |
| 3 | Tích hợp động cơ vector hóa DuckDB + Apache Arrow Zero-copy (Tầng 3); cài đặt lớp Feature Store tối ưu *Point-in-Time Join* (*Semijoin*, tái sử dụng đặc trưng, kiểm thử chống rò rỉ dữ liệu — Tầng 4). | Tháng 03/2027 – Tháng 04/2027 *(Tháng 4–5)* | Châu Quốc Bảo, Nguyễn Hoàng Long |
| 4 | Xây dựng đường ống nạp huấn luyện `tf.data` (`AUTOTUNE`, bộ nhớ đệm chia sẻ — Tầng 5); tích hợp trọn vẹn 5 tầng và xây dựng mô hình ML phát hiện gian lận (LightGBM, XGBoost, MLP). | Tháng 04/2027 – Tháng 05/2027 *(Tháng 5–6)* | Võ Huỳnh Minh Sang, Nguyễn Hoàng Long |
| 5 | Chạy bộ kiểm chứng đầu-cuối 5 bước tăng dần (`B0`, `S1`–`S5`) ở chế độ Cold/Warm Cache; phân tích thống kê, vẽ biểu đồ định lượng và đánh giá đánh đổi liên tầng. | Tháng 05/2027 – Tháng 06/2027 *(Tháng 6–7)* | Châu Quốc Bảo *(chủ trì)*, Nguyễn Đình Cường, Nguyễn Hoàng Long |
| 6 | Đóng gói mã nguồn mở & tài liệu tái lập trên GitHub; hoàn thiện Báo cáo tổng kết đề tài NCKHSV, viết và gửi bài báo khoa học; chuẩn bị bảo vệ nghiệm thu. | Tháng 06/2027 – Tháng 07/2027 *(Tháng 7–8)* | Võ Huỳnh Minh Sang *(chủ trì)* và cả nhóm |

---

## 14. Sản phẩm khoa học và công nghệ của đề tài *(Không kể Báo cáo tổng kết)*

| STT | Chủng loại sản phẩm | Yêu cầu về chất lượng cần đạt của sản phẩm | Số lượng *(đơn vị)* |
| :-: | :--- | :--- | :-: |
| 1 | Bài báo khoa học | Trình bày kiến trúc khung tối ưu xuyên tầng `OpenML-LakeOpt` và kết quả thực nghiệm kiểm chứng đầu-cuối trên bài toán phát hiện gian lận giao dịch tài chính; gửi đăng Tạp chí Khoa học Trường Đại học Sài Gòn hoặc Kỷ yếu Hội thảo Khoa học Sinh viên / Hội nghị quốc gia chuyên ngành CNTT (FAIR/RIVF); đáp ứng chuẩn trích dẫn IEEE và quy định về liêm chính học thuật. | 01 bài |
| 2 | Sản phẩm phần mềm / Bộ mã nguồn kiểm chứng mở | Kho mã nguồn mở `OpenML-LakeOpt` đóng gói bằng Docker (MinIO + Delta Lake + DuckDB/Arrow + mô-đun PIT Join Feature Store + `tf.data` + bộ kịch bản benchmark 5 bước tự động trên PaySim và TPCx-AI UC10), kèm tài liệu hướng dẫn cài đặt và tái lập 100% kết quả thực nghiệm. | 01 bộ |

*Cam kết của chủ nhiệm đề tài:* Kết quả thực hiện đề tài này không trùng lặp với sản phẩm, công trình khoa học khác đã công bố.

---

## 15. Khả năng ứng dụng và phát triển của đề tài

### 15.1. Khả năng ứng dụng thực tiễn

- **Ứng dụng trong đào tạo và nghiên cứu tại Trường Đại học Sài Gòn:** Bộ mã nguồn và hạ tầng container `OpenML-LakeOpt` có thể đưa trực tiếp vào làm bài thực hành chuyên sâu hoặc tài liệu tham khảo cho sinh viên Khoa Công nghệ Thông tin trong các học phần *Nhập môn Dữ liệu lớn*, *Kho dữ liệu*, *Học máy* và *Phương pháp Nghiên cứu Khoa học*, giúp sinh viên tiếp cận tư duy kỹ thuật hệ thống đầu-cuối từ lưu trữ đám mây đến huấn luyện mô hình AI mà không cần chi phí thuê cụm thương mại đắt đỏ.
- **Ứng dụng trong doanh nghiệp vừa và nhỏ và lĩnh vực Tài chính – Fintech:** Kiến trúc tham chiếu 100% mã nguồn mở và bộ quy tắc tối ưu phân vùng, *Point-in-Time Join* không rò rỉ dữ liệu giúp các nhóm kỹ thuật dữ liệu xây dựng đường ống phát hiện gian lận giao dịch, chấm điểm tín dụng hoặc dự báo chuỗi thời gian ổn định, tiết kiệm tài nguyên phần cứng và tránh lệ thuộc nhà cung cấp (*vendor lock-in*).

### 15.2. Hướng phát triển của đề tài trong tương lai

Trên nền tảng kết quả đạt được của đề tài cấp Trường, nhóm định hướng phát triển nghiên cứu theo **lộ trình 03 giai đoạn mở rộng**:

1. **Giai đoạn 1 — Bộ tối ưu hóa chi phí xuyên tầng tự động (*Unified Cross-layer Cost-based Optimizer*):** Phát triển cơ chế truyền gợi ý ngữ nghĩa từ mức bán tự động sang mô hình tối ưu tự hành (kết hợp ước lượng phân vị *KLL sketches* với mô hình học máy dự báo chi phí I/O–CPU), cho phép hệ thống tự động đề xuất lược đồ nén, khóa Z-Order, bảng đặc trưng cần vật chất hóa và dung lượng bộ nhớ đệm chia sẻ liên tác vụ theo tải công việc thực tế.
2. **Giai đoạn 2 — Mở rộng sang kiến trúc *AI-Ready Lakehouse* đa phương thức và Vector/RAG:** Mở rộng nền tảng Delta Lake mã nguồn mở để lưu trữ nguyên bản dữ liệu phi cấu trúc (hình ảnh, văn bản chứng từ tài chính) cùng các cột vector nhúng độ chính xác thấp (`FP16`, `BF16`, quantized vectors), tích hợp chỉ mục tìm kiếm vector gần đúng (HNSW/IVF-PQ) ngay trong tầng thực thi vector hóa và hỗ trợ toán tử gộp chuỗi (`map + groupby + batch fusion`) phục vụ bài toán truy xuất tăng cường (RAG) và tinh chỉnh mô hình ngôn ngữ lớn (LLM).
3. **Giai đoạn 3 — Mở rộng triển khai cụm phân tán đám mây và suy luận thời gian thực (*Online Feature Serving*):** Triển khai bộ khung lên cụm đa nút Kubernetes (tích hợp truyền dữ liệu phân tán qua *Apache Arrow Flight* và `tf.data.service`), đồng thời mở rộng kho đặc trưng sang chế độ phục vụ trực tuyến độ trễ mili giây (kết hợp Redis/RocksDB đồng bộ từ Delta Lake Streaming) cho hệ thống cảnh báo gian lận thanh toán theo thời gian thực.

---

## 16. Kinh phí thực hiện đề tài NCKH của sinh viên

- **Tổng kinh phí:** **3.000.000 đ** *(theo mức tham chiếu đề tài Loại C — điều chỉnh theo thông báo khung kinh phí hiện hành của Trường)*
- **Trong đó:** Ngân sách Nhà nước: **3.000.000 đ** | Các nguồn kinh phí khác: **0 đ**
- **Đơn vị tính:** đồng | **Số tiền bằng chữ:** *Ba triệu đồng chẵn.*

| TT | Nội dung chi | Kinh phí *(đồng)* |
| :-: | :--- | --: |
| **1** | **Chi tiền công thực hiện đề tài:** *(tổng mục 1)*<br>- Thù lao chủ nhiệm đề tài, quản lý chung: `500.000`<br>- Điều tra, khảo sát ban đầu, xây dựng đề cương, thuyết minh...: `500.000`<br>- Khảo sát, nghiên cứu thực địa, tổng hợp tài liệu, viết báo cáo...: `1.000.000` | **2.000.000** |
| **2** | **Chi thuê khoán chuyên môn:** *(tổng mục 2)*<br>- Thuê nhập liệu, xử lý số liệu: `0`<br>- Phân tích mẫu thí nghiệm, đo đạc, xử lý kết quả đo...: `400.000`<br>- Các công việc thuê khác: `0` | **400.000** |
| **3** | **Mua nguyên vật liệu:** *(tổng mục 3 — phải có hóa đơn, xuất VAT nếu vượt quá 200.000đ)*<br>- Hóa chất: `0`<br>- Dụng cụ: `0`<br>- Tài liệu tham khảo: `200.000`<br>- Các nguyên vật liệu khác phục vụ nghiên cứu: `0` | **200.000** |
| **4** | **Chi phí khác:** *(tổng mục 4 — phải có hóa đơn, xuất VAT nếu vượt quá 200.000đ)*<br>- Phí tham dự hội nghị/hội thảo: `200.000`<br>- In ấn, pho to: `200.000`<br>- Thuê phương tiện, địa điểm nghiên cứu, ...: `0` | **400.000** |
| | **Tổng số** | **3.000.000** |

---

*Ngày … tháng … năm 2026*

| Duyệt của Khoa | Xác nhận của Chủ tịch Hội đồng xét duyệt *(chỉ dùng sau khi đã xét duyệt)* | Cán bộ hướng dẫn *(Ký và ghi rõ họ tên)* | Chủ nhiệm đề tài *(Ký và ghi rõ họ tên)* |
| :---: | :---: | :---: | :---: |
| | | | |

**XÁC NHẬN CỦA TRƯỜNG ĐẠI HỌC SÀI GÒN**  
**TL. HIỆU TRƯỞNG**  
**TRƯỞNG PHÒNG QUẢN LÝ KHOA HỌC**

**TS. Nguyễn Đăng Thuấn**
