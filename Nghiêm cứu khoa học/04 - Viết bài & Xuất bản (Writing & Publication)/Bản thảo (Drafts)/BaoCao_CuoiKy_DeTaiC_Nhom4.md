# ĐỀ CƯƠNG NGHIÊN CỨU KHOA HỌC

Cơ sở đào tạo: Trường Đại học Sài Gòn, Khoa Công nghệ Thông tin  
Học phần: Phương pháp Nghiên cứu Khoa học trong Công nghệ Thông tin  
Tên đề tài: *Tối ưu hóa xuyên tầng đường ống dữ liệu học máy trên Data Lakehouse mã nguồn mở cho bài toán phát hiện gian lận tài chính*  
Lớp: `DCT123C4`  
Nhóm sinh viên thực hiện:
1. Võ Huỳnh Minh Sang, MSSV: `3123411256`, Nhóm trưởng
2. Nguyễn Đình Cường, MSSV: `3123411043`
3. Châu Quốc Bảo, MSSV: `3123411024`
4. Nguyễn Hoàng Long, MSSV: `3123411179`

Giảng viên hướng dẫn: Vũ Ngọc Thanh Sang  
Thời gian hoàn thiện đề cương: Tháng 12 năm 2026

---

# LỜI MỞ ĐẦU

Trong các hệ thống học máy quy mô lớn vận hành trên hạ tầng đám mây, tốc độ huấn luyện và độ tin cậy của mô hình chịu chi phối trực tiếp bởi toàn bộ chuỗi quản trị dữ liệu phía sau. Chuỗi này đi từ định dạng tệp cột trên lưu trữ đối tượng đám mây (Cloud Object Storage), tầng bảng giao dịch ACID, động cơ thực thi truy vấn, kho đặc trưng (Feature Store) cho tới đường ống nạp dữ liệu trực tuyến vào bộ tăng tốc GPU hoặc TPU. Khi chỉ tối ưu riêng lẻ từng tầng, điểm nghẽn thường dịch chuyển sang tầng liền kề thay vì rút ngắn thời gian thực thi đầu-cuối.

Đề cương nghiên cứu này tổng hợp phản biện năm công trình tiêu biểu công bố giai đoạn 2020 đến 2023 tại PVLDB và ACM SIGMOD, đối chiếu với thực trạng triển khai trong nước để xác định bốn khoảng trống kỹ thuật ở cấp độ liên tầng. Trên nền tảng đó, nhóm đề xuất khung tối ưu hóa xuyên tầng mã nguồn mở `OpenML-LakeOpt` kết hợp cơ chế truyền gợi ý ngữ nghĩa xuyên tầng và giao thức kiểm chứng đầu-cuối năm bước tăng dần, áp dụng cho bài toán phát hiện gian lận giao dịch tài chính.

Cuốn đề cương gồm bốn chương nội dung chính, phần kết luận đề cương và tài liệu tham khảo. Chương 1 trình bày lý do chọn đề tài, mục tiêu, phạm vi và câu hỏi nghiên cứu. Chương 2 tổng quan năm công trình nền tảng, tình hình trong nước và chỉ ra bốn khoảng trống kỹ thuật. Chương 3 mô tả chi tiết phương pháp đề xuất, thiết kế thực nghiệm, kế hoạch triển khai trong 08 tháng, phân công nhân sự, sản phẩm dự kiến và dự trù kinh phí. Chương 4 phân tích các cặp đánh đổi kỹ thuật, phương án kiểm soát rủi ro và định hướng mở rộng, trước khi khép lại ở phần kết luận đề cương và tài liệu tham khảo.

---

# CHƯƠNG 1: ĐẶT VẤN ĐỀ, MỤC TIÊU VÀ PHẠM VI NGHIÊN CỨU

## 1.1. Lý do chọn đề tài và bối cảnh kỹ thuật

Khối lượng dữ liệu giao dịch tài chính tăng nhanh cùng chi phí lưu trữ đối tượng đám mây thấp trên Amazon S3, Azure ADLS, Google Cloud Storage hay MinIO đã thúc đẩy nhiều tổ chức chuyển từ kiến trúc hai lớp rời rạc giữa Data Lake và Data Warehouse sang mô hình hợp nhất Data Lakehouse. Mô hình này quản trị tập trung dữ liệu trên định dạng cột mở có giao dịch ACID, qua đó phục vụ đồng thời truy vấn phân tích SQL và huấn luyện mô hình học máy.

Khi băng thông mạng đám mây tiến gần ngưỡng 100 Gbps và bộ tăng tốc phần cứng xử lý đại số tuyến tính nhanh hơn trước rất nhiều, bài toán cung cấp dữ liệu liên tục, nhất quán và không rò rỉ nhãn thời gian cho quy trình MLOps gặp phải sự dịch chuyển liên hoàn của bốn nút thắt kỹ thuật:

1. Ở giao điểm giữa tầng tệp lưu trữ và tầng bảng ACID, Delta Lake đặt lớp giao dịch lên tệp Apache Parquet. Do Parquet phụ thuộc vào các thuật toán nén đa dụng tốn CPU như Snappy, Zstd và đặt siêu dữ liệu ở phần đuôi tệp (footer), CPU giải nén sớm bị bão hòa trên mạng 100 Gbps.
2. Ở giao điểm giữa tầng bảng ACID và động cơ tính toán, khi Delta Lake đã cắt giảm đáng kể thao tác đọc đĩa nhờ nhật ký `_delta_log`, cơ chế bỏ qua tệp và phân cụm Z-Order, điểm nghẽn chuyển sang chi phí CPU cùng bộ thu gom rác (GC) của máy ảo JVM trên Apache Spark.
3. Ở giao điểm giữa tầng tính toán và kho đặc trưng học máy, quá trình tạo tập huấn luyện chuỗi thời gian cho bài toán phát hiện gian lận thanh toán phải chạy lặp lại phép ghép theo mốc thời gian (Point-in-Time Join). Phép ghép này bắt buộc thỏa mãn điều kiện $t_{\text{feat}} \le t_{\text{obs}}$ để phòng tránh rò rỉ dữ liệu thời gian (Data Leakage), nhưng lại phát sinh lượng xáo trộn mạng lớn và lãng phí tài nguyên tính toán lặp.
4. Ở giao điểm giữa kho đặc trưng và bộ tăng tốc huấn luyện, khâu đọc, giải mã, xáo trộn và gom lô trên CPU có thể chiếm tới 30% tổng thời gian tính toán của cụm sản xuất, khiến GPU hoặc TPU phải chờ dữ liệu, trong khi các lượt dò siêu tham số (hyperparameter tuning) lại đọc và tiền xử lý lặp cùng một tập dữ liệu.

Chuỗi điểm nghẽn nối tiếp đó đặt ra yêu cầu xây dựng một phương pháp tối ưu hóa xuyên tầng trên nền tảng mã nguồn mở, đi kèm giao thức kiểm chứng thống nhất từ đầu đến cuối để đo đạc công bằng hiệu quả của từng lớp kỹ thuật.

## 1.2. Mục tiêu nghiên cứu

### 1.2.1. Mục tiêu chung

Đề tài hướng tới thiết kế, cài đặt tích hợp và kiểm chứng thực nghiệm khung tối ưu hóa xuyên tầng mã nguồn mở `OpenML-LakeOpt` trên nền tảng Data Lakehouse năm tầng, gắn với giao thức đo đạc hiệu năng đầu-cuối cho bài toán phát hiện gian lận giao dịch tài chính. Mục tiêu là rút ngắn đáng kể thời gian chuẩn bị và nạp dữ liệu huấn luyện, loại bỏ hoàn toàn hiện tượng rò rỉ dữ liệu thời gian và hình thành bộ công cụ tái lập mở phục vụ đào tạo, nghiên cứu và triển khai thực tế.

### 1.2.2. Các mục tiêu cụ thể

- Mục tiêu 1, ký hiệu MT1: Thiết kế kiến trúc năm tầng mã nguồn mở trên MinIO chuẩn S3 và cơ chế truyền gợi ý ngữ nghĩa xuyên tầng (Cross-layer Semantic Hinting) để đồng bộ danh sách cột thực dùng, khóa thực thể và cửa sổ thời gian từ lớp ML xuống phân vùng, gom tệp nhỏ, Z-Order của Delta Lake và lớp quét Parquet qua DuckDB cùng Apache Arrow Zero-copy.
- Mục tiêu 2, ký hiệu MT2: Xây dựng Feature Store chống rò rỉ dữ liệu thực thi Point-in-Time Join áp dụng Semijoin, kiểm tra phân vị và tái sử dụng đặc trưng vật chất hóa theo nguyên lý FeathrPO, nối thẳng sang `tf.data` có `AUTOTUNE` và bộ nhớ đệm chia sẻ, bảo đảm 0% rò rỉ tương lai và giảm 40% đến 60% thời gian chuẩn bị, nạp tập huấn luyện so với Spark và Parquet tuần tự.
- Mục tiêu 3, ký hiệu MT3: Thiết lập bộ kiểm chứng đầu-cuối năm bước tăng dần trên Docker cho hai tập PaySim và TPCx-AI UC10, đo thời gian trung vị, P95, thông lượng vào ra, CPU, RAM và chất lượng phân loại theo PR-AUC, ROC-AUC, F1-Score.
- Mục tiêu 4, ký hiệu MT4: Hệ thống hóa các đánh đổi kỹ thuật giữa năm tầng, đóng gói kho mã nguồn mở `OpenML-LakeOpt` tái lập 100%, gửi đăng ít nhất 01 bài báo khoa học và xác lập lộ trình mở rộng ba giai đoạn.

## 1.3. Đối tượng, phạm vi và câu hỏi nghiên cứu

Đối tượng nghiên cứu là chuỗi kiến trúc năm tầng của hạ tầng dữ liệu học máy trên Data Lakehouse đám mây, cơ chế tối ưu hóa xuyên tầng trong `OpenML-LakeOpt` và giao thức kiểm chứng hiệu năng đầu-cuối cho phát hiện gian lận tài chính.

Về công nghệ và dữ liệu, đề tài dùng hệ sinh thái mã nguồn mở đóng gói Docker gồm MinIO, Parquet, Delta Lake, DuckDB, Apache Arrow, Feature Store Python, TensorFlow `tf.data` và các mô hình LightGBM, XGBoost, MLP trên tập PaySim 6,36 triệu giao dịch và TPCx-AI UC10 mức SF1 đến SF10.

Về thời gian và tổ chức thực hiện, đề tài triển khai trong 08 tháng, từ 12/2026 đến 07/2027, tại Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn theo quy mô đề tài nghiên cứu và phát triển kỹ thuật cấp cơ sở.

Ba câu hỏi nghiên cứu dẫn dắt đề tài gồm:

- Câu hỏi RQ1: Các điểm nghẽn hiệu năng dịch chuyển như thế nào qua năm tầng hạ tầng dữ liệu học máy và đâu là những khoảng trống khi ghép nối đồng thời cả năm tầng?
- Câu hỏi RQ2: Cơ chế truyền gợi ý ngữ nghĩa xuyên tầng kết hợp Arrow Zero-copy, tối ưu Point-in-Time Join và bộ nhớ đệm chia sẻ trong `OpenML-LakeOpt` giải quyết đồng thời bài toán hiệu năng, tính tái lập mở và yêu cầu 0% rò rỉ dữ liệu như thế nào?
- Câu hỏi RQ3: Giao thức kiểm chứng đầu-cuối cần được thiết kế ra sao để cô lập công bằng tác động của từng tầng dưới Định luật Amdahl, cân bằng các đánh đổi kỹ thuật và định hướng phát triển cho giai đoạn tiếp theo?

---

# CHƯƠNG 2: TỔNG QUAN NGHIÊN CỨU VÀ KHOẢNG TRỐNG KỸ THUẬT

## 2.1. Tầng 1: Định dạng tệp cột mở và nén nhẹ với BtrBlocks

Công trình *"BtrBlocks: Efficient Columnar Compression for Data Lakes"* do Maximilian Kuschewski, David Sauerwein, Adnan Alhomssi và Viktor Leis thuộc TU Munich và FAU, Đức, công bố tháng 6/2023 trên *Proceedings of the ACM on Management of Data (PACMMOD)*, Tập 1, Số 2, Bài 118, trang `118:1–118:26`, `Online ISSN: 2836-6573`, DOI: `10.1145/3589263`. Ấn phẩm nằm trong Web of Science Core Collection nhóm ESCI và kế thừa xếp hạng CORE A\* của hội nghị ACM SIGMOD.

Trên hạ tầng mạng 100 Gbps dùng AWS `c5n.18xlarge`, Apache Parquet bị nghẽn CPU khi giải nén Snappy hoặc Zstd và tốn tới 3 lượt HTTP GET tuần tự cho mỗi cột do đặt siêu dữ liệu ở đuôi tệp. Khảo sát bộ chuẩn Public BI Benchmark gồm 43 bảng, 2.451 cột với 119,5 GB dữ liệu, BtrBlocks đề xuất khung nén đệ quy đa tầng (Cascading Compression) tối đa ba tầng chuyên biệt cho `Double`, `String` và `Integer` để đưa dữ liệu về mảng số nguyên khai thác `SIMD-FastPFOR`, `SIMD-FastBP128` và `RLE`. Hệ thống chọn lược đồ nén bằng lấy mẫu phân tầng 1% gồm `10 × 64` phần tử trên mỗi khối 64.000 dòng, chỉ tốn 1,2% CPU với độ lệch tỷ lệ nén 3,3%, kết hợp mã hóa số thực Pseudodecimal, nén chuỗi Dict cùng FSST và nguyên tắc tách rời siêu dữ liệu (Orthogonal Metadata) giải nén theo lô bằng AVX2.

Trên năm tập Public BI đọc từ Amazon S3, BtrBlocks đạt thông lượng nén $T_c = 86,2\text{ Gbps}$, tiệm cận giới hạn phần cứng 91 Gbps, băng thông giải nén gốc $T_u = 174,6\text{ GB/s}$ và chi phí `$0,97` cho 10 lượt quét, tương đương `10,31` lượt trên mỗi đô la. Kết quả này nhanh hơn 3,48 lần về $T_c$ và 2,22 lần về $T_u$ so với Parquet dùng Zstd đạt `24,8 Gbps`, nhanh hơn 2,60 lần so với Parquet dùng Snappy đạt `33,2 Gbps` và rẻ hơn 1,8 đến 2,6 lần. Tuy vậy, BtrBlocks gặp rào cản tương thích vì Delta Lake và các thư viện ML Python mặc định gắn với Apache Parquet, đồng thời giải nén khối 64.000 dòng chưa thuận lợi cho truy vấn điểm. Do đó, đề cương kế thừa nguyên lý nén nhẹ và đẩy phép chiếu, lọc sớm của BtrBlocks nhưng triển khai trên Apache Parquet để giữ tương thích hoàn toàn với Delta Lake.

![Hình 2.1: Thông lượng quét S3 và hiệu quả chi phí của BtrBlocks so với Parquet, tái tạo từ Figure 1 và Table 5 của SIGMOD 2023](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_2_BtrBlocks_S3Scan.png>)

## 2.2. Tầng 2: Tầng bảng giao dịch ACID với Delta Lake

Bài báo *"Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores"* do nhóm 21 tác giả từ Databricks, UC Berkeley, Stanford và CWI Amsterdam gồm Michael Armbrust, Tathagata Das, Reynold Xin, Peter Boncz, Ali Ghodsi, Matei Zaharia và cộng sự công bố tháng 8/2020 trên *PVLDB*, Tập 13, Số 12, trang `3411–3424`, `ISSN: 2150-8097`, DOI: `10.14778/3415478.3415560`. Ấn phẩm đạt hạng Scopus Q1 với Source ID `21100199855`, có mặt trên Web of Science và xếp hạng CORE A\*.

Delta Lake khắc phục tình trạng thiếu giao dịch ACID, hỏng bảng khi ghi lỗi và thao tác liệt kê tệp `LIST` chậm trên hồ dữ liệu truyền thống bằng nhật ký giao dịch phi máy chủ `_delta_log` lưu chuỗi tệp JSON kèm Checkpoint Parquet sau mỗi 10 giao dịch. Kết hợp với cơ chế kiểm soát đồng thời lạc quan (Optimistic Concurrency Control, viết tắt OCC), hệ thống bảo đảm mức cô lập Snapshot Isolation và Serializable. Ở tầng tối ưu truy vấn và vòng đời dữ liệu, Delta Lake tích hợp thống kê `min/max` để bỏ qua tệp không liên quan (Data Skipping), lệnh gom tệp nhỏ `OPTIMIZE`, phân cụm đa chiều Z-Order, du hành thời gian (Time Travel) giúp tái lập đúng phiên bản tập huấn luyện và kiến trúc Medallion qua ba lớp Bronze, Silver và Gold.

Trên bài đo TPC-DS 1 TB Power Test chạy trên cụm AWS gồm 1 Driver và 8 Worker `i3.2xlarge`, Delta Lake hoàn thành trong 0,93 giờ, nhanh hơn 1,55 lần và giảm 35,4% thời gian so với 1,44 giờ của 3rd-Party Spark Parquet, đồng thời nhanh hơn 4,04 lần và giảm 75,3% thời gian so với 3,76 giờ của 3rd-Party Presto. Hạn chế còn lại là Delta Lake vẫn phụ thuộc vào tệp Parquet mặc định, dễ xung đột OCC khi nhiều luồng ghi nhỏ xảy ra đồng thời và chưa tự động căn chỉnh phân vùng hay Z-Order theo nhu cầu truy xuất của đường ống học máy phía trên.

![Hình 2.2: Kiến trúc đường ống Medallion trên tầng bảng ACID Delta Lake, tái tạo từ Figure 1 của PVLDB 2020](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_3_DeltaLake_Medallion.png>)

## 2.3. Tầng 3: Động cơ thực thi truy vấn vector hóa với Photon

Bài báo *"Photon: A Fast Query Engine for Lakehouse Systems"* do 24 tác giả tại Databricks gồm Alexander Behm, Shoumik Palkar, Reynold Xin, Matei Zaharia và cộng sự công bố tại *ACM SIGMOD '22*, trang `2326–2339`, DOI: `10.1145/3514221.3526054`, đạt giải *SIGMOD 2022 Industry Best Paper Award*. Hội nghị xếp hạng CORE A\*, lập chỉ mục trong Scopus và Web of Science CPCI-S.

Khi Delta Lake cắt giảm mạnh thao tác đọc đĩa, điểm nghẽn chuyển sang chi phí CPU và bộ thu gom rác của máy ảo JVM trên Spark SQL. Photon xây dựng động cơ thực thi vector hóa viết thuần bằng C++ khai thác tập lệnh SIMD và nhúng trong Executor của Databricks Runtime. Động cơ dùng mô hình thông dịch theo lô cột `Column Batch + Position List` kết hợp C++ template biên dịch sẵn, bảng băm vector hóa ba pha, thích nghi vi mô cấp batch với Adaptive Join Compaction, all-ASCII SIMD và Adaptive Shuffle Encoding, cùng cơ chế triển khai từng phần (Partial Rollout) truyền con trỏ `OffHeapColumnVector` qua Zero-copy JNI chỉ tốn 23 ns hay 0,06% tổng thời gian.

Trên bộ chuẩn TPC-H quy mô SF=3000, Photon tăng tốc trung bình 4,0 lần, cao nhất tới 23 lần ở truy vấn Q1 và lập kỷ lục kiểm toán TPC-DS 100 TB. Riêng truy vấn TPC-DS Q24 trên cụm 16 nút, bật Adaptive Join Compaction rút thời gian từ 120 giây xuống 76 giây, nhanh hơn 1,55 lần so với mức 118 giây của Databricks Runtime mặc định. Trở ngại lớn nhất của Photon là mã nguồn đóng thương mại độc quyền trên Databricks và việc phải quay về JVM khi gặp hàm Python UDF cho học máy. Vì vậy, đề cương thay thế vai trò thực thi vector hóa C++ và SIMD này bằng động cơ mã nguồn mở DuckDB cùng Apache Arrow Zero-copy.

![Hình 2.3: Kiến trúc động cơ vector hóa Photon tích hợp trong Databricks Runtime, tái tạo từ Figure 1 của SIGMOD 2022](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_6_Photon_Arch.png>)

## 2.4. Tầng 4: Kho đặc trưng học máy với FeathrPO

Công trình *"Optimizing Data Pipelines for Machine Learning in Feature Stores"* do nhóm 10 tác giả tại Microsoft Gray Systems Lab gồm Rui Liu, Kwanghyun Park, Fotis Psallidas, Jesús Camacho-Rodríguez và cộng sự công bố tháng 8/2023 trên *PVLDB*, Tập 16, Số 13, trang `4230–4239`, DOI: `10.14778/3625054.3625060`. Công trình đạt Scopus Q1, Web of Science và hạng CORE A\*.

Trong quy trình MLOps, phép ghép theo mốc thời gian Point-in-Time Join bắt buộc mỗi nhãn tại $t_{\text{obs}}$ chỉ ghép với đặc trưng mới nhất tại $t_{\text{feat}} \le t_{\text{obs}}$ để tuyệt đối không gây rò rỉ dữ liệu tương lai, nhưng lại tạo lưu lượng xáo trộn mạng rất lớn. FeathrPO bổ sung lớp tối ưu không xâm lấn vào kho đặc trưng Feathr dựa trên ba trụ cột: mô hình chi phí dùng KLL Sketches đạt độ chính xác ước lượng 96,84% đến 99,73% so với 89,61% đến 92,19% của Spark; cơ chế Matcher và Rewriter chỉ tính lại phần chênh lệch (delta) kết hợp rút gọn Semijoin theo khoảng `[min_ts, max_ts]`; và thuật toán chọn bố cục phân vùng thời gian bằng quy hoạch nguyên nhị phân (Binary Integer Programming, viết tắt BIP) giải trong 6 đến 7 giây bằng Google OR-Tools.

Trên bốn tập dữ liệu `TPCx-AI UC7`, `TPCx-AI UC10`, `Kaggle-Favorita` và `Kaggle-eCommerce`, FeathrPO tăng tốc tới 3,00 lần ở bài toán phát hiện gian lận tài chính `TPCx-AI UC10` và 2,50 lần với thuật toán Union Merge, duy trì mức cải thiện 1,3 đến 2,3 lần từ SF1 đến SF100. Hạn chế của FeathrPO là mới can thiệp ở tầng kế hoạch logic của Spark JVM nên chưa tận dụng động cơ C++ và Arrow Zero-copy, còn việc vật chất hóa đặc trưng vẫn cấu hình thủ công và chưa nối thẳng sang `tf.data`.

![Hình 2.4: Hệ số cải thiện hiệu năng PIT Join của FeathrPO trên bốn tập dữ liệu, tái tạo từ Figure 12 của PVLDB 2023](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_9_FeathrPO_Speedup.png>)

## 2.5. Tầng 5: Đường ống nạp dữ liệu huấn luyện với tf.data

Bài báo *"tf.data: A Machine Learning Data Processing Framework"* do bốn tác giả Derek G. Murray, Jiří Šimša, Ana Klimovic và Ihor Indyk tại Google công bố tháng 8/2021 trên *PVLDB*, Tập 14, Số 12, trang `2945–2958`, DOI: `10.14778/3476311.3476374`. Ấn phẩm thuộc Scopus Q1, Web of Science và đạt hạng CORE A\*.

Khảo sát hàng triệu tác vụ huấn luyện tại Google cho thấy 30% tổng thời gian tính toán tiêu tốn cho đường ống đầu vào và 75% tác vụ có dung lượng sau tiền xử lý nhỏ hơn dữ liệu thô đọc qua mạng. Hệ thống `tf.data` kết hợp ba lớp tối ưu: song song hóa phần mềm bằng `interleave`, `map(num_parallel_calls)` và `prefetch` kèm đọc phi tất định; tối ưu đồ thị tĩnh qua Grappler để gộp toán tử `map + batch`, `map + map`, `map + filter` và vector hóa phép biến đổi; cùng cơ chế tối ưu động `AUTOTUNE` duyệt hai chiều cây Iterator, mô hình hóa bằng hàng đợi M/M/1/k với xác suất rỗng $p_{\text{empty}}$ và giải bằng Gradient Descent.

Trên bộ chuẩn MLPerf cấu hình `8×TPUv3`, `tf.data` rút ngắn thời gian hội tụ đầu-cuối trung bình 7,0 lần, đạt đỉnh 21,0 lần với ResNet-50 và 22,0 lần với SSD, trong đó `AUTOTUNE` bám sát cấu hình chuyên gia tinh chỉnh thủ công trong phạm vi dưới 1% ở 4 trên 5 bài chuẩn. Dù bộ đo gốc thực hiện trên bài toán thị giác máy tính và xử lý ngôn ngữ, cơ chế song song hóa `interleave`, `map`, `prefetch` và tự tinh chỉnh `AUTOTUNE` áp dụng trực tiếp cho đường ống nạp lô tensor dữ liệu bảng trong phát hiện gian lận tài chính. Hai giới hạn lớn còn tồn tại là `tf.data` chưa tự động đẩy phép chiếu cột, lọc hàng xuống tầng lưu trữ Lakehouse và chưa có sẵn bộ nhớ đệm chia sẻ giữa các lượt dò siêu tham số liên tiếp.

![Hình 2.5: Hệ số tăng tốc huấn luyện đầu-cuối của tf.data trên bộ chuẩn MLPerf, tái tạo từ Figure 8 của PVLDB 2021](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_2_11_tfdata_MLPerf.png>)

## 2.6. Tình hình nghiên cứu trong nước, bảng đối chiếu và bốn khoảng trống kỹ thuật

Tại Việt Nam, tốc độ phát triển của thanh toán điện tử và ngân hàng số làm tăng mạnh nhu cầu xử lý dữ liệu giao dịch quy mô lớn cho bài toán phát hiện gian lận. Tuy nhiên, khảo sát các công trình tại hội nghị trong nước như FAIR, RIVF, NICS và thực tế triển khai cho thấy hai mảng vẫn tách rời. Nhánh thuật toán học máy thường huấn luyện trên tệp CSV tĩnh cỡ nhỏ, ít xử lý giao dịch ACID và nguy cơ rò rỉ dữ liệu chuỗi thời gian. Ngược lại, nhánh hạ tầng Dữ liệu lớn mới dừng ở thu thập và lưu trữ phục vụ báo cáo BI mà thiếu lớp Feature Store chống rò rỉ dữ liệu và tối ưu nạp huấn luyện.

Bảng dưới đây đối chiếu năm công trình nền tảng quốc tế và hướng ánh xạ vào khung đề xuất `OpenML-LakeOpt`.

| Tiêu chí so sánh | Tầng 1: BtrBlocks | Tầng 2: Delta Lake | Tầng 3: Photon | Tầng 4: FeathrPO | Tầng 5: tf.data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Ấn phẩm và xếp hạng | ACM SIGMOD 2023, WoS ESCI, CORE A\* | PVLDB 2020, Scopus Q1, WoS, CORE A\* | ACM SIGMOD 2022, Best Industry Paper, CORE A\* | PVLDB 2023, Scopus Q1, WoS, CORE A\* | PVLDB 2021, Scopus Q1, WoS, CORE A\* |
| Nút thắt giải quyết | Parquet giải nén chậm trên mạng 100 Gbps | Object Store thiếu ACID, tệp nhỏ, LIST chậm | Chi phí CPU, JVM và GC của Spark SQL | PIT Join chậm, shuffle lớn, tính lặp đặc trưng | Nghẽn CPU tiền xử lý làm GPU, TPU nhàn rỗi |
| Kỹ thuật cốt lõi | Nén đệ quy ≤ 3 tầng, lấy mẫu 1%, FSST, AVX2 | `_delta_log`, OCC, Data Skipping, Z-Order, Time Travel | C++ vector hóa SIMD, Adaptive Join Compaction, JNI | KLL sketches, tái sử dụng delta, Semijoin, BIP | `Dataset`/`Iterator`, Grappler fusion, `AUTOTUNE` |
| Kết quả định lượng | $T_c = 86,2\text{ Gbps}$, nhanh 2,6× đến 3,5× Parquet | Nhanh 1,55× Spark Parquet, 4,04× Presto trên TPC-DS 1 TB | TB 4,0× TPC-H, đỉnh 23× Q1, kỷ lục TPC-DS 100 TB | Tăng tốc 1,4× đến 3,00× trên `TPCx-AI UC10` | Tăng tốc hội tụ TB 7,0×, đỉnh 21× đến 22× |
| Ánh xạ vào `OpenML-LakeOpt` | Parquet nén nhẹ, đẩy phép chiếu và lọc sớm trên MinIO | Tầng bảng Delta Lake căn chỉnh Z-Order theo gợi ý ML | Thay thế mở bằng DuckDB C++/SIMD và Arrow Zero-copy | Mô-đun PIT Join Semijoin và tái sử dụng 0% rò rỉ | `tf.data` bật `AUTOTUNE` và bộ nhớ đệm chia sẻ |

![Hình 2.6: Tổng hợp định lượng hiệu quả cải thiện từ năm công trình nền tảng trên các mốc đối chứng riêng](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_3_TongHop_5Tang.png>)

Hình 2.6 tổng hợp mức cải thiện công bố riêng của năm công trình. Do mỗi công trình đo trên tập dữ liệu, hạ tầng và mốc cơ sở `1,0×` khác nhau đồng thời chịu ràng buộc của Định luật Amdahl, tuyệt đối không thể cộng hay nhân các hệ số này để suy đoán tốc độ đầu-cuối. Tổng hợp bức tranh trong và ngoài nước, bốn khoảng trống kỹ thuật cốt lõi được xác lập:

1. Thiếu cơ chế truyền gợi ý ngữ nghĩa xuyên tầng. Năm công trình đều tối ưu cục bộ trong phạm vi từng tầng nên tầng học máy chưa truyền ngược danh sách cột sử dụng, khóa thực thể và cửa sổ thời gian xuống Delta Lake và tầng tệp cột.
2. Rào cản mã nguồn đóng và chi phí sao chép bộ nhớ giữa C++ và Python. Photon là sản phẩm đóng của Databricks, BtrBlocks chưa tương thích sẵn với Delta Lake, còn giao tiếp Spark JVM sang Python ML vẫn tốn chi phí tuần tự hóa lớn.
3. Tính toán trùng lặp giữa các lượt dò siêu tham số. Các hệ thống hiện có chưa kết hợp tái sử dụng phép ghép Point-in-Time Join theo phần chênh lệch với bộ nhớ đệm chia sẻ liên tác vụ ở tầng `tf.data`.
4. Thiếu giao thức kiểm chứng đầu-cuối thống nhất. Năm công trình sử dụng năm bộ chuẩn và mốc cơ sở `1,0×` khác nhau nên không thể cộng hoặc nhân trực tiếp hệ số tăng tốc theo Định luật Amdahl.

---

# CHƯƠNG 3: PHƯƠNG PHÁP ĐỀ XUẤT, KẾ HOẠCH VÀ DỰ TRÙ KINH PHÍ

## 3.1. Kiến trúc năm tầng mã nguồn mở `OpenML-LakeOpt`

Để vượt qua rào cản mã nguồn đóng của Photon và tình trạng rời rạc giữa năm tầng, đề cương đề xuất thiết kế khung tối ưu hóa xuyên tầng mã nguồn mở `OpenML-LakeOpt` minh họa ở Hình 3.1, đóng gói hoàn chỉnh bằng Docker để tái lập trực tiếp trên máy tính phòng thí nghiệm lẫn máy chủ doanh nghiệp vừa và nhỏ.

![Hình 3.1: Kiến trúc khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_1_OpenML_LakeOpt_Arch.png>)

Các lớp kỹ thuật của `OpenML-LakeOpt` kết nối khép kín từ lưu trữ đối tượng tới vòng lặp huấn luyện:

- Hạ tầng lưu trữ đối tượng dùng MinIO tương thích Amazon S3 `s3a://` lưu dữ liệu giao dịch tài chính PaySim và TPCx-AI UC10.
- Tầng 1 dùng Apache Parquet cấu hình nén nhẹ Zstd hoặc Snappy kết hợp mã hóa từ điển Dictionary và RLE theo kiểu cột, bật đẩy phép chiếu và lọc sớm để giảm dung lượng đọc S3 theo tinh thần BtrBlocks.
- Tầng 2 dùng Delta Lake mã nguồn mở với `_delta_log`, phân vùng theo ngày và loại giao dịch, lệnh `OPTIMIZE` gom tệp nhỏ, phân cụm Z-Order theo khóa tài khoản và Time Travel khóa phiên bản dữ liệu huấn luyện.
- Tầng 3 thay thế vai trò mã nguồn đóng của Photon bằng động cơ phân tích vector hóa C++ và SIMD mã nguồn mở DuckDB [15], đọc trực tiếp siêu dữ liệu Delta Lake và xuất kết quả sang Python qua Apache Arrow Zero-copy để triệt tiêu chi phí JVM và tuần tự hóa.
- Tầng 4 xây dựng mô-đun Feature Store bằng Python và SQL thực thi phép ghép Point-in-Time Join đa bảng theo ba nguyên lý của FeathrPO gồm rút gọn Semijoin theo `[min_ts, max_ts]`, kiểm tra phân bố phân vị và tái sử dụng đặc trưng đã vật chất hóa theo phần chênh lệch.
- Tầng 5 tích hợp TensorFlow `tf.data` bật `interleave`, `map` song song, `prefetch`, `AUTOTUNE`, bổ sung bộ nhớ đệm chia sẻ liên tác vụ cho các vòng dò siêu tham số của LightGBM, XGBoost và MLP.

## 3.2. Cơ chế truyền gợi ý ngữ nghĩa xuyên tầng

Điểm mới trung tâm của `OpenML-LakeOpt` là cơ chế truyền gợi ý ngữ nghĩa xuyên tầng giúp xóa bỏ tối ưu cục bộ qua bốn bước khép kín:

1. Tại Tầng 5 và Tầng 4, bộ phân tích đặc tả đọc cấu hình đặc trưng của bài toán phát hiện gian lận để trích xuất bộ tứ gợi ý ngữ nghĩa $\mathcal{H} = (\mathcal{C}_{\text{used}}, k_{\text{entity}}, [t_{\min}, t_{\max}], W_{\text{agg}})$. Trong đó $\mathcal{C}_{\text{used}}$ là tập cột thực sự đưa vào mô hình, $k_{\text{entity}}$ là khóa định danh tài khoản nguồn và đích, $[t_{\min}, t_{\max}]$ là khoảng thời gian huấn luyện và $W_{\text{agg}}$ là các cửa sổ trượt 1 giờ, 24 giờ và 7 ngày.
2. Bộ điều phối truyền ngược $\mathcal{H}$ xuống Tầng 2 và Tầng 1 để tự động cấu hình khóa phân vùng thời gian `tx_date`, khóa phân cụm Z-Order theo `(k_entity, timestamp)` và áp bộ lọc cắt cột, lọc hàng ngay tại lớp quét Parquet trên MinIO. Bước này xử lý trực tiếp thực trạng 75% tác vụ ML đọc thừa dữ liệu đã nêu trong nghiên cứu `tf.data` [5].
3. Tại Tầng 3 và Tầng 4, DuckDB nạp trực tiếp lát cắt tối giản từ Delta Lake, rút gọn Semijoin trên khoảng mở rộng $[t_{\min} - \max(W_{\text{agg}}), t_{\max}]$ và đối chiếu khóa băm bảng đặc trưng đã vật chất hóa để tái sử dụng phần trùng lặp. Sau đó hệ thống thực thi `ASOF JOIN` bảo đảm chặt điều kiện $t_{\text{feat}} \le t_{\text{obs}}$, kèm bộ kiểm thử đơn vị xác minh 0% rò rỉ dữ liệu, rồi chuyển kết quả sang Python dưới dạng bảng Arrow không sao chép bộ nhớ.
4. Tại Tầng 5, `tf.data` tiếp nhận mảng tensor trực tiếp từ Arrow, bật `AUTOTUNE` cân bằng CPU và bộ đệm, đồng thời lưu chữ ký băm $(\text{delta\_version}, \mathcal{H})$ vào vùng nhớ đệm chia sẻ. Khi chạy 10 đến 20 lượt dò siêu tham số trên cùng lát cắt, các lượt sau dùng thẳng tập đặc trưng đã chuẩn bị thay vì lặp lại truy vấn S3 và phép ghép thời gian.

## 3.3. Thiết kế giao thức kiểm chứng đầu-cuối năm bước tăng dần

Để đánh giá công bằng hiệu quả tích lũy của từng tầng theo RQ3, đề cương thiết kế giao thức kiểm chứng đầu-cuối năm bước tăng dần (5-Step Ablation Benchmark) chạy trên cùng cụm Docker cố định với hai tập dữ liệu phát hiện gian lận tài chính [16]. Tập thứ nhất là PaySim Synthetic Financial Dataset gồm `6.362.620` giao dịch di động, khoảng `493 MB`, `743` bước thời gian trong 30 ngày với tỷ lệ gian lận `0,129%`, được bổ sung bảng đặc trưng lịch sử tài khoản theo cửa sổ 1 giờ, 24 giờ và 7 ngày. Tập thứ hai là TPCx-AI Use Case 10 sinh ở ba mức `SF1`, `SF3` và `SF10` để kiểm tra khả năng mở rộng. Cả hai tập đều chia theo trục thời gian (Temporal Split) theo tỷ lệ `70%` huấn luyện, `15%` kiểm định và `15%` kiểm thử.

![Hình 3.2: Giao thức kiểm chứng đầu-cuối năm bước tăng dần trên PaySim và TPCx-AI UC10](<../../99 - Đính kèm (Attachments)/clean_v2/Hinh_3_2_Ablation_Protocol.png>)

Sáu cấu hình đối chứng tăng dần được thiết lập như bảng sau.

| STT | Cấu hình | Thành phần kích hoạt tăng dần | Mục tiêu đo đạc và giả thuyết kiểm chứng |
| :-: | :-: | :--- | :--- |
| 1 | B0 | Spark với tệp CSV hoặc Parquet cơ sở, PIT Join trực tiếp không lọc, nạp Python tuần tự | Thiết lập mốc hiệu năng nền `1,0×` cho đường ống học máy chưa tối ưu. |
| 2 | S1 | Nén cột Parquet nhẹ với Zstd, Snappy, Dictionary, RLE cùng đẩy phép chiếu và lọc sớm theo $\mathcal{C}_{\text{used}}$ | Định lượng mức giảm dung lượng đĩa và lưu lượng byte đọc từ MinIO S3. |
| 3 | S2 | Bảng Delta Lake có `_delta_log`, phân vùng thời gian, `OPTIMIZE` và Z-Order theo $k_{\text{entity}}$ | Đo tỷ lệ bỏ qua tệp, tốc độ lọc lát cắt và tính toàn vẹn ACID, Time Travel. |
| 4 | S3 | Động cơ vector hóa DuckDB đọc trực tiếp Delta Lake và xuất Apache Arrow Zero-copy | Đo mức giảm chi phí CPU, JVM và chi phí chuyển dữ liệu sang Python ML. |
| 5 | S4 | Lớp Feature Store PIT Join tối ưu với Semijoin, tái sử dụng delta và kiểm thử 0% rò rỉ | Đo mức rút ngắn thời gian ghép chuỗi thời gian và lượng xáo trộn mạng. |
| 6 | S5 | Đường ống `tf.data` bật `interleave`, `map`, `prefetch`, `AUTOTUNE` và bộ nhớ đệm chia sẻ | Đo thông lượng nạp mẫu, tổng thời gian 10 lượt dò siêu tham số và độ chính xác mô hình. |

Mỗi cấu hình chạy lặp tối thiểu 05 lần độc lập, tách riêng trạng thái bộ nhớ đệm nguội (Cold Cache) và bộ nhớ đệm nóng (Warm Cache), báo cáo trung vị, phân vị P95 và kiểm định phi tham số Mann-Whitney U hoặc Wilcoxon ở mức $\alpha = 0,05$, đồng thời đối chiếu PR-AUC, ROC-AUC và F1-Score của ba mô hình phân loại gian lận để xác nhận việc tối ưu hạ tầng không làm suy giảm chất lượng dự báo. Quy trình đo tăng dần từ `B0` đến `S5` trực tiếp khắc phục hạn chế của năm mốc đo rời rạc đã phân tích tại Hình 2.6.

## 3.4. Kết quả nguyên mẫu tiền đề và kế hoạch thực hiện trong 08 tháng

Trước khi mở rộng trọn vẹn năm tầng, nhóm đã dựng và đo thử trên máy thật một nguyên mẫu tiếp nhận và lưu trữ giao dịch PaySim bằng Docker Compose gồm Kafka KRaft, PySpark micro-batch, MinIO S3, Parquet Snappy và DuckDB SQL. Nhật ký kiểm chứng xác nhận ba kết quả nền quan trọng: đường ống đọc từ Kafka, cách ly lỗi sang Quarantine/DLQ và khử trùng lặp đạt đỉnh 300.395 bản ghi mỗi giây ở vi lô `10.000` dòng với độ trễ `33,29 ms` và độ chính xác phân loại 100%; Parquet Snappy trên `100.000` giao dịch giảm 81,0% dung lượng so với JSON Lines từ `34,93 MB` xuống `6,63 MB` và giảm 52,3% so với CSV; kịch bản gom tệp nhỏ trên MinIO giảm 80% số tệp từ `45` xuống `9` tệp, giữ nguyên 100% mã băm `SHA-256` và giúp truy vấn cắt phân vùng trên DuckDB nhanh hơn 1,9 lần từ `6,33 ms` xuống `3,33 ms`.

Trên nền hạ tầng container đã ổn định đó, chu kỳ triển khai 08 tháng từ tháng 12/2026 đến tháng 07/2027 được chia thành sáu gói công việc gắn trực tiếp với các chỉ tiêu kết quả dự kiến và phương thức nghiệm thu từng tầng.

| STT | Gói việc và thời gian | Nội dung triển khai dự kiến và mục tiêu | Chỉ tiêu kết quả dự kiến cần đạt | Phương thức kiểm chứng nghiệm thu |
| :-: | :-: | :--- | :--- | :--- |
| 1 | WP1, 12/2026–01/2027 | Hoàn thiện tổng quan, chốt đặc tả kiến trúc năm tầng `OpenML-LakeOpt`, bộ tứ gợi ý ngữ nghĩa $\mathcal{H}$ và lược đồ Medallion trên MinIO S3 cho MT1. | Bản đặc tả v1.0 hoàn chỉnh; cấu trúc gợi ý $\mathcal{H}$ ánh xạ thông suốt 5 tầng. | Báo cáo thiết kế được GVHD Vũ Ngọc Thanh Sang phê duyệt. |
| 2 | WP2, 01/2027–02/2027 | Nâng cấp Docker lên Delta Lake ACID có `_delta_log`, `OPTIMIZE`, Z-Order; nạp đủ PaySim và sinh TPCx-AI UC10 `SF1`–`SF10`; thử nghiệm Tầng 1 và Tầng 2 cho MT1, MT2. | Giảm 75%–82% dung lượng so với JSON, cắt 40%–60% byte đọc S3, giảm ≥ 80% tệp nhỏ, Data Skipping đạt 60%–75% và 100% Time Travel. | So sánh dung lượng, byte đọc S3, mã băm `SHA-256` và nhật ký `_delta_log` giữa `B0`, `S1`, `S2`. |
| 3 | WP3, 03/2027–04/2027 | Tích hợp DuckDB đọc Delta Lake xuất Arrow Zero-copy cho Tầng 3; lập trình Feature Store PIT Join áp dụng Semijoin, kiểm tra phân vị, tái sử dụng delta cho MT2. | Truy vấn lát cắt nhanh hơn 2,0×–3,5×, giảm ≥ 50% đỉnh RAM; PIT Join nhanh hơn 1,8×–2,8× và bảo đảm 0% rò rỉ dữ liệu tương lai. | Đo Median, P95, đỉnh RAM của `S3`, `S4` và chạy bộ unit test nhân quả thời gian đạt 100%. |
| 4 | WP4, 04/2027–05/2027 | Xây dựng đường ống `tf.data` bật `AUTOTUNE` cùng bộ nhớ đệm chia sẻ theo $(\text{delta\_version}, \mathcal{H})$ cho Tầng 5; nối khép kín 5 tầng và huấn luyện LightGBM, XGBoost, MLP cho MT2. | Thông lượng nạp mẫu tăng 2,0×–4,0×; giảm 60%–75% thời gian chuẩn bị dữ liệu trên 10 lượt dò siêu tham số; độ lệch PR-AUC, ROC-AUC, F1-Score dưới ±0,5%. | Đo Cold/Warm Cache trên 10 lượt tuning của `S5` và đối chiếu chất lượng mô hình trên tập kiểm thử 15% cuối. |
| 5 | WP5, 05/2027–06/2027 | Tự động hóa và chạy trọn bộ kiểm chứng năm bước tăng dần `B0` và `S1`–`S5` lặp tối thiểu 05 lần; kiểm định thống kê và phân tích đánh đổi liên tầng cho MT3. | Tổng thời gian chuẩn bị và nạp huấn luyện đầu-cuối `S5` giảm 40%–60% so với `B0` ở mức $p < 0,05$; mở rộng ổn định từ `SF1` đến `SF10`. | Xuất bộ số liệu JSON/CSV, kết quả kiểm định Mann-Whitney U/Wilcoxon và chuỗi biểu đồ 300 DPI. |
| 6 | WP6, 06/2027–07/2027 | Đóng gói kho mã nguồn mở `OpenML-LakeOpt` tái lập bằng một lệnh Docker Compose; viết Báo cáo tổng kết, gửi đăng 01 bài báo khoa học và nghiệm thu cho MT4. | Kho mã nguồn v1.0 chạy lại 100% trên máy sạch RAM từ 16 GB; hoàn thiện bản thảo bài báo chuẩn IEEE và hồ sơ nghiệm thu. | Kiểm thử tái lập từ đầu trên máy sạch và nộp đầy đủ hồ sơ nghiệm thu đề tài. |

Nhóm quản lý mã nguồn theo nhánh Git từ `feat/layer-1` đến `feat/layer-5`, tích hợp kiểm thử tự động cho toàn vẹn dữ liệu và điều kiện $t_{\text{feat}} \le t_{\text{obs}}$, đồng thời họp rà soát tiến độ 02 tuần một lần cùng Giảng viên hướng dẫn để xử lý sớm các phát sinh kỹ thuật.

## 3.5. Phân công thực hiện và danh mục sản phẩm dự kiến

Công việc khảo cứu nền tảng và lập trình triển khai các phân hệ của `OpenML-LakeOpt` được phân bổ cân đối 25% khối lượng cho mỗi thành viên lớp `DCT123C4`.

| STT | Thành viên và MSSV | Vai trò và công trình phụ trách | Nhiệm vụ triển khai và mô-đun bàn giao |
| :-: | :--- | :--- | :--- |
| 1 | Võ Huỳnh Minh Sang, `3123411256` | Chủ nhiệm đề tài, chủ trì WP1, WP4, WP6; Tầng 2 Delta Lake và Tầng 5 tf.data | Điều phối tiến độ và báo cáo GVHD; thiết kế giao thức gợi ý ngữ nghĩa `semantic_hints/`; nâng cấp `delta_table_manager/` ACID, Z-Order, Time Travel; xây dựng `tfdata_pipeline/` có bộ nhớ đệm chia sẻ; tổng biên tập Báo cáo tổng kết và bài báo khoa học. |
| 2 | Nguyễn Đình Cường, `3123411043` | Thành viên 2, chủ trì WP2, phối hợp WP5; Tầng 1 BtrBlocks và MinIO S3 | Chuẩn hóa cụm `docker-compose.yml` năm tầng và MinIO S3; lập trình bộ nạp `data_loader/` cho PaySim và TPCx-AI UC10; thử nghiệm cấu hình nén Parquet nhẹ, đẩy phép chiếu và lọc sớm; đo dung lượng đĩa và lưu lượng đọc S3 cho `B0`, `S1`. |
| 3 | Châu Quốc Bảo, `3123411024` | Thành viên 3, chủ trì WP3 phần Tầng 3 và WP5; Tầng 3 Photon, DuckDB và Benchmark | Xây dựng mô-đun `vectorized_engine/` dùng DuckDB C++/SIMD đọc Delta Lake xuất Apache Arrow Zero-copy; phát triển khung tự động hóa `benchmark_runner/` cho sáu cấu hình đối chứng, kiểm định thống kê và xuất bộ biểu đồ thực nghiệm 300 DPI. |
| 4 | Nguyễn Hoàng Long, `3123411179` | Thành viên 4, chủ trì WP3 phần Tầng 4, phối hợp WP4, WP5; Tầng 4 FeathrPO và ML | Xây dựng mô-đun `feature_store_pit/` tối ưu PIT Join bằng Semijoin, phân vị và tái sử dụng delta kèm bộ kiểm thử 0% rò rỉ dữ liệu; lập trình kịch bản huấn luyện `fraud_models/` cho LightGBM, XGBoost, MLP và tổng hợp phân tích đánh đổi năm tầng. |

Ngoài Báo cáo tổng kết đề tài khi nghiệm thu, nhóm cam kết bàn giao bốn nhóm sản phẩm khoa học và công nghệ:

| STT | Chủng loại sản phẩm | Mô tả chi tiết và yêu cầu chất lượng dự kiến | Số lượng |
| :-: | :--- | :--- | :-: |
| 1 | Bài báo khoa học | Trình bày kiến trúc `OpenML-LakeOpt`, cơ chế truyền gợi ý ngữ nghĩa và kết quả kiểm chứng năm bước trên PaySim và TPCx-AI UC10; gửi đăng Tạp chí Khoa học Trường Đại học Sài Gòn, Kỷ yếu Hội thảo Khoa học Sinh viên hoặc hội nghị quốc gia FAIR, RIVF theo chuẩn trích dẫn IEEE. | 01 bài |
| 2 | Phần mềm mã nguồn mở `OpenML-LakeOpt` | Kho mã nguồn công khai trên GitHub đóng gói Docker Compose gồm năm phân hệ `data_loader/`, `semantic_hints/` và `delta_table_manager/`, `vectorized_engine/`, `feature_store_pit/`, `tfdata_pipeline/` và `fraud_models/`, chạy ổn định trên máy phổ thông RAM từ 16 GB. | 01 bộ |
| 3 | Bộ công cụ kiểm chứng và dữ liệu kết quả | Khung chạy tự động `benchmark_runner/` cho sáu cấu hình `B0` và `S1`–`S5` tách Cold và Warm Cache, đi kèm số liệu JSON/CSV, kịch bản kiểm định thống kê và mã vẽ biểu đồ 300 DPI giúp tái lập 100% kết quả. | 01 bộ |
| 4 | Tài liệu kỹ thuật và học liệu thực hành | Hướng dẫn cài đặt từng bước, sơ đồ kiến trúc, kịch bản thực hành Lakehouse kết hợp MLOps và bảng khuyến nghị cấu hình tối ưu theo quy mô dữ liệu dành cho sinh viên và kỹ sư dữ liệu. | 01 bộ |

Về khả năng ứng dụng thực tiễn, bộ sản phẩm hướng tới ba địa chỉ sử dụng cụ thể. Tại Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn, bộ mã nguồn Docker chạy trên máy phòng thực hành không cần tài khoản đám mây trả phí nên có thể đưa trực tiếp vào bài thực hành cho các học phần Dữ liệu lớn, Kho dữ liệu và Học máy. Tại các doanh nghiệp vừa và nhỏ cùng tổ chức Fintech trong nước, kiến trúc 100% mã nguồn mở giúp triển khai bài toán phát hiện gian lận, chấm điểm tín dụng hoặc phòng chống rửa tiền (AML) ngay trên máy chủ nội bộ mà không chịu phí bản quyền nền tảng đám mây đóng. Trong cộng đồng nghiên cứu khoa học dữ liệu, giao thức kiểm chứng năm bước kèm bộ kiểm thử 0% rò rỉ cung cấp mốc đối chứng mở để đánh giá khách quan các thuật toán lưu trữ, truy vấn và nạp dữ liệu mới.

## 3.6. Dự trù kinh phí và hiệu quả kinh tế kỹ thuật

Tổng kinh phí dự trù cho chu kỳ thực hiện 08 tháng là 15.000.000 đồng, bằng chữ là Mười lăm triệu đồng chẵn. Cơ cấu dự trù được xây dựng theo đặc thù kinh tế kỹ thuật của dự án kỹ sư dữ liệu và học máy, phân bổ hợp lý giữa công lao động phát triển phần mềm, hạ tầng tính toán đám mây cho kiểm chứng mở rộng, thiết bị sao lưu dữ liệu và chi phí công bố, nghiệm thu.

| STT | Hạng mục và nội dung chi tiết | Kinh phí (đồng) | Tỷ trọng | Cơ sở tính toán và yêu cầu chứng từ |
| :-: | :--- | --: | :-: | :--- |
| **1** | **Chi công lao động kỹ sư nghiên cứu và phát triển phần mềm** | **9.000.000** | **60,0%** | Phân bổ theo khối lượng gói việc WP1–WP6 và bảng phân công |
| 1.1 | Thiết kế kiến trúc xuyên tầng, quản lý kỹ thuật và điều phối hệ thống | 2.500.000 | 16,7% | Chủ nhiệm điều phối 08 tháng và ghép nối năm tầng |
| 1.2 | Lập trình năm tầng `OpenML-LakeOpt`, Feature Store PIT Join và kiểm thử | 4.500.000 | 30,0% | Bốn thành viên triển khai mã nguồn và kiểm thử 0% rò rỉ |
| 1.3 | Tự động hóa benchmark, kiểm định thống kê, viết báo cáo và bài báo | 2.000.000 | 13,3% | Xử lý số liệu đa quy mô và bản thảo chuẩn IEEE |
| **2** | **Chi thuê hạ tầng tính toán và lưu trữ đám mây thực nghiệm** | **3.600.000** | **24,0%** | Hóa đơn điện tử dịch vụ đám mây theo sử dụng thực tế |
| 2.1 | Thuê máy chủ ảo 16 vCPU, 64 GB RAM, NVMe 500 GB đo kiểm độc lập trên máy sạch cho `PaySim` và `TPCx-AI UC10` (`SF1`–`SF10`) | 2.400.000 | 16,0% | 800.000 đ/tháng × 3 tháng giai đoạn WP3–WP5, tách nhiễu nền Cold/Warm Cache |
| 2.2 | Thuê GPU đám mây NVIDIA T4/L4 theo giờ dò siêu tham số MLP trên `tf.data` | 1.200.000 | 8,0% | 400.000 đ/tháng × 3 tháng giai đoạn WP4–WP5 |
| **3** | **Chi thiết bị lưu trữ dự phòng và sao lưu dữ liệu** | **1.000.000** | **6,7%** | Hóa đơn bán lẻ hoặc hóa đơn VAT hợp lệ |
| 3.1 | Ổ cứng di động SSD 500 GB sao lưu dữ liệu chuẩn, ảnh Docker và nhật ký đo | 1.000.000 | 6,7% | Lưu trữ bộ tái lập hoàn chỉnh nộp kèm nghiệm thu |
| **4** | **Chi công bố khoa học, in ấn và hoàn thiện hồ sơ** | **1.400.000** | **9,3%** | Hóa đơn, biên lai hợp lệ theo quy định tài chính |
| 4.1 | Lệ phí phản biện và đăng bài tại hội nghị CNTT hoặc tạp chí khoa học | 800.000 | 5,3% | Hỗ trợ công bố 01 bài báo khoa học sản phẩm đề tài |
| 4.2 | In màu sơ đồ, biểu đồ 300 DPI và đóng quyển đề cương, báo cáo tổng kết | 600.000 | 4,0% | 04 bộ hồ sơ hoàn chỉnh × 150.000 đ/bộ |
| | **TỔNG KINH PHÍ THỰC HIỆN ĐỀ TÀI** | **15.000.000** | **100,0%** | *Bằng chữ: Mười lăm triệu đồng chẵn.* |

Xét về hiệu quả kinh tế kỹ thuật, mức dự trù 15.000.000 đồng cân bằng giữa chi phí thù lao kỹ sư và chất lượng môi trường thực nghiệm nhờ hai lựa chọn thiết kế. Thứ nhất, toàn bộ ngăn xếp phần mềm năm tầng đều là mã nguồn mở đóng gói trên Docker nên chi phí bản quyền bằng 0 đồng, tiết kiệm đáng kể so với việc thuê cụm thương mại Databricks và Photon ước tính từ 30 đến 50 triệu đồng cho cùng khối lượng thử nghiệm 08 tháng. Thứ hai, giai đoạn lập trình và kiểm thử đơn vị cục bộ tận dụng 04 máy tính cá nhân của thành viên có CPU từ 8 luồng, RAM 16 đến 32 GB, SSD NVMe từ 512 GB cùng máy chủ phòng thực hành Khoa Công nghệ Thông tin, chỉ dành 3.600.000 đồng thuê tài nguyên đám mây theo nhu cầu trong 03 tháng cao điểm WP3 đến WP5 để bảo đảm kết quả đo `SF10` và huấn luyện GPU có độ tin cậy cao.

---

# CHƯƠNG 4: ĐÁNH ĐỔI KỸ THUẬT, RỦI RO VÀ ĐỊNH HƯỚNG MỞ RỘNG

## 4.1. Phân tích năm cặp đánh đổi kỹ thuật liên tầng

Khi ghép đồng thời năm tầng vào một đường ống duy nhất, việc tối ưu một chỉ tiêu có thể tạo áp lực ngược lên tầng kế cận. Bảng dưới đây phân tích trước năm cặp đánh đổi kỹ thuật và phương án cân bằng dự kiến áp dụng trong `OpenML-LakeOpt`.

| STT | Cặp tầng liên kết | Nội dung đánh đổi | Phương án xử lý dự kiến trong `OpenML-LakeOpt` |
| :-: | :--- | :--- | :--- |
| 1 | Tầng 1 và Tầng 2 | Tốc độ giải nén tối đa so với độ phổ cập chuẩn mở | Nén nhẹ kiểu BtrBlocks giải nén nhanh hơn nhưng thiếu tương thích sẵn với Delta Lake; cân bằng bằng Parquet cấu hình nhẹ gồm Snappy hoặc Zstd mức thấp, Dictionary, RLE cùng đẩy phép chiếu sớm. |
| 2 | Tầng 2 và Tầng 3 | Tính nhất quán ACID chặt so với độ trễ ghi thời gian thực | Nhật ký `_delta_log` và OCC bảo đảm ACID, Time Travel nhưng dễ xung đột khi ghi nhỏ liên tục; khắc phục bằng gom lô micro-batch và chạy `OPTIMIZE` định kỳ. |
| 3 | Tầng 3 và Tầng 4 | Tốc độ C++/SIMD so với độ linh hoạt của UDF Python ML | Động cơ C++ tăng tốc mạnh toán tử SQL nhưng suy giảm nếu gọi Python UDF; xử lý bằng viết phép `ASOF` và PIT Join trực tiếp trong SQL vector hóa rồi chuyển bảng qua Apache Arrow Zero-copy. |
| 4 | Tầng 4 và Object Store | Tính toán sẵn đặc trưng so với chi phí đĩa và độ tươi dữ liệu | Vật chất hóa toàn bộ đặc trưng gây phình dung lượng đĩa, còn tính động lại tốn CPU; giải quyết bằng tái sử dụng lát cắt delta trong giới hạn ngân sách dung lượng. |
| 5 | Tầng 4 và Tầng 5 | Tiền xử lý trực tuyến linh hoạt so với băng thông mạng và tính lặp | `tf.data` tránh lưu trùng dữ liệu nhưng đọc lặp khi dò siêu tham số; khắc phục bằng gợi ý ngữ nghĩa cắt cột sớm kết hợp bộ nhớ đệm chia sẻ theo khóa $(\text{delta\_version}, \mathcal{H})$. |

## 4.2. Điều kiện triển khai và phương án kiểm soát rủi ro

Trong quá trình hiện thực hóa đề cương ở quy mô máy trạm phòng thí nghiệm hay máy chủ doanh nghiệp vừa và nhỏ, nhóm dự báo ba rủi ro kỹ thuật và phương án xử lý tương ứng:

- Rủi ro giới hạn bộ nhớ trên máy đơn: Động cơ DuckDB đạt hiệu năng cao nhất khi dữ liệu trung gian nằm gọn trong RAM. Ở quy mô `SF10` của TPCx-AI UC10 hoặc tập dữ liệu vượt 32 GB, nhóm sẽ bật cơ chế tràn đĩa tạm trên ổ SSD NVMe và chia mảnh cửa sổ thời gian khi phát triển cục bộ, đồng thời sử dụng máy chủ ảo đám mây 16 vCPU, 64 GB RAM đã dự trù ở Mục 3.6 để chạy đo đạc độc lập trong giai đoạn WP3 đến WP5.
- Giới hạn phạm vi kiểu dữ liệu ở phiên bản v1.0: Giai đoạn thực hiện 08 tháng tập trung hoàn toàn vào dữ liệu bảng có cấu trúc và chuỗi thời gian giao dịch tài chính. Các dạng dữ liệu phi cấu trúc như ảnh, văn bản chứng từ và vector nhúng được tách sang giai đoạn mở rộng nhằm bảo đảm tiến độ nghiệm thu.
- Rủi ro nạp nhầm bản đệm cũ khi cập nhật đặc trưng: Cơ chế bộ nhớ đệm chia sẻ dùng khóa băm $(\text{delta\_version}, \mathcal{H})$ yêu cầu mọi thay đổi về logic tính đặc trưng hoặc luật gán nhãn phải tăng phiên bản bảng Delta Lake tương ứng và gắn kiểm thử tự động để ngăn hiện tượng đọc bản đệm lỗi thời.

## 4.3. Định hướng mở rộng sau giai đoạn thực hiện đề tài

Sau khi hoàn thành và nghiệm thu phiên bản v1.0 của `OpenML-LakeOpt`, hướng nghiên cứu dự kiến mở rộng theo ba giai đoạn nối tiếp:

1. Giai đoạn thứ nhất nâng cấp cơ chế truyền gợi ý ngữ nghĩa từ bán tự động sang bộ tối ưu hóa chi phí xuyên tầng tự động, kết hợp KLL Sketches với mô hình dự báo chi phí vào ra và CPU để tự chọn lược đồ nén, khóa Z-Order, bảng đặc trưng cần vật chất hóa và dung lượng bộ nhớ đệm chia sẻ.
2. Giai đoạn thứ hai mở rộng kiến trúc sang mô hình AI-Ready Lakehouse đa phương thức và Vector/RAG, lưu thêm dữ liệu phi cấu trúc cùng cột vector nhúng `FP16`, `BF16` hoặc lượng tử hóa trên Delta Lake, tích hợp chỉ mục tìm kiếm gần đúng HNSW hay IVF-PQ vào động cơ C++ và bổ sung toán tử gộp cho đường ống nạp văn bản phục vụ truy xuất tăng cường và tinh chỉnh mô hình ngôn ngữ lớn.
3. Giai đoạn thứ ba triển khai mở rộng từ cụm container đơn máy sang cụm đa nút Kubernetes tích hợp Apache Arrow Flight và `tf.data.service`, đồng bộ luồng đặc trưng từ Delta Lake Streaming sang kho truy xuất độ trễ mức mili giây như Redis hoặc RocksDB cho bài toán cảnh báo gian lận trực tuyến.

---

# KẾT LUẬN ĐỀ CƯƠNG

Cuốn đề cương đã hoàn thiện cơ sở lý luận, phương pháp kỹ thuật và kế hoạch tổ chức thực hiện cho bài toán tối ưu hóa xuyên tầng đường ống dữ liệu học máy trên Data Lakehouse mã nguồn mở. Qua khảo cứu năm công trình nền tảng giai đoạn 2020 đến 2023 và đối chiếu với thực trạng triển khai trong nước, đề cương chỉ rõ quy luật dịch chuyển điểm nghẽn qua năm tầng và bốn khoảng trống kỹ thuật cần giải quyết ở RQ1. Từ đó, nhóm đề xuất kiến trúc `OpenML-LakeOpt` cùng cơ chế truyền gợi ý ngữ nghĩa xuyên tầng và giao thức kiểm chứng đầu-cuối năm bước tăng dần trên PaySim và TPCx-AI UC10 nhằm giải đáp trực tiếp RQ2 và RQ3.

Về tính khả thi, phương án triển khai được xây dựng trên nền nguyên mẫu tiếp nhận và lưu trữ đã kiểm chứng bằng số liệu thực tế, gắn với sáu gói công việc trong 08 tháng, phân công đồng đều 25% khối lượng cho mỗi thành viên, bốn nhóm sản phẩm đầu ra đo lường được và dự trù kinh phí 15.000.000 đồng cân đối giữa công kỹ sư phát triển phần mềm, hạ tầng đám mây kiểm chứng mở rộng và chi phí công bố, nghiệm thu.

Chủ nhiệm và các thành viên nhóm nghiên cứu cam kết thực hiện trung thực, đúng tiến độ toàn bộ nội dung thiết kế, mã nguồn, thực nghiệm và sản phẩm công bố đã nêu trong đề cương, tuân thủ nghiêm chuẩn mực liêm chính học thuật và công khai mã nguồn mở phục vụ đào tạo, nghiên cứu tại Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn.

---

# TÀI LIỆU THAM KHẢO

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
