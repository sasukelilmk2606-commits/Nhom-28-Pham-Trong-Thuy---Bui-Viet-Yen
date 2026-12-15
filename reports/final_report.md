# Kiểm định Chi-Square để phân tích mối liên quan giữa thói quen ăn sáng và rối loạn tiêu hóa chức năng ở sinh viên

**Nhóm 28, học phần ET3168, Đại học Bách khoa Hà Nội**

## Tóm tắt

Nghiên cứu đánh giá mối liên quan giữa tần suất ăn sáng và rối loạn tiêu hóa chức năng (FGID) ở sinh viên y năm nhất. Nhóm phân tích thứ cấp dữ liệu cắt ngang công khai của Tran và cộng sự. Trong 400 bản ghi nguồn, 397 bản ghi được dùng cho phân tích chính. Nhóm so sánh ăn sáng hằng ngày với không hằng ngày bằng Pearson Chi-square, sau đó ước lượng tỷ số chênh (OR) bằng hồi quy logistic và kiểm tra độ nhạy bằng logistic Firth.

Trong mẫu chính, 41/397 sinh viên có FGID (10,3%). Tỷ lệ là 12,5% (22/176) ở nhóm ăn sáng không hằng ngày và 8,6% (19/221) ở nhóm ăn sáng hằng ngày. Chênh lệch là 3,9 điểm phần trăm (KTC 95% từ −2,1 đến 10,4). Kiểm định Pearson cho χ²(1) = 1,611, p = 0,204. OR thô là 1,52 (KTC 95% 0,79–2,91). OR hiệu chỉnh là 1,09 (0,52–2,25), gần với kết quả Firth 1,09 (0,54–2,21). Dữ liệu chưa đủ để kết luận tỷ lệ FGID khác nhau giữa hai nhóm. Khoảng tin cậy còn rộng và dữ liệu cắt ngang chỉ cho phép đánh giá mối liên quan tại thời điểm khảo sát.

**Từ khóa: ăn sáng, FGID, sinh viên y, Chi-square, hồi quy logistic.**

## 1. Đặt vấn đề

Rối loạn tiêu hóa chức năng trong nghiên cứu này gồm khó tiêu chức năng (FD) và hội chứng ruột kích thích (IBS). Tran và cộng sự ghi nhận 41 trong 400 sinh viên y năm nhất đáp ứng tiêu chí FGID. Bài báo tập trung vào sức khỏe tâm thần và đã trình bày tần suất ăn sáng ở bảng mô tả, nhưng không báo cáo OR hiệu chỉnh riêng cho biến này trong mô hình FGID [1].

Yamamoto và cộng sự nghiên cứu 8.923 sinh viên tại Nhật Bản và ghi nhận OR hiệu chỉnh 1,60 (KTC 95% 1,10–2,32) giữa bỏ bữa sáng và FD theo Rome III [2]. Điểm còn bỏ ngỏ trên dữ liệu Tran là khi phân nhóm hằng ngày và không hằng ngày, mức chênh lệch FGID là bao nhiêu và ước lượng thay đổi thế nào sau hiệu chỉnh.

## 2. Mục tiêu và giả thuyết

Mục tiêu chính là ước lượng tỷ lệ FGID trong từng nhóm ăn sáng và kiểm định sự độc lập giữa hai biến ở mức ý nghĩa 0,05. Mục tiêu bổ sung là ước lượng OR thô, OR hiệu chỉnh và độ ổn định của kết quả khi thay đổi cách xử lý dữ liệu hoặc phương pháp ước lượng. H₀ là tần suất ăn sáng và FGID độc lập trong quần thể nghiên cứu. Hₐ là hai biến có liên quan.



## 3. Đối tượng và phương pháp

### 3.1. Thiết kế, nguồn và biến số

Phân tích thứ cấp dữ liệu cắt ngang thu vào tháng 2/2022 tại Đại học Y Dược TP.HCM trong đợt khám sức khỏe đầu khóa. Nghiên cứu gốc mời 419 sinh viên y năm nhất, có 400 người hoàn thành khảo sát và cung cấp mẫu xét nghiệm nước tiểu. Bộ S1 Data dạng XLSX công khai kèm bài báo và là nguồn của phân tích này [1, 3].

|Thành phần|Định nghĩa phân tích|
|---|---|
|Quần thể|Sinh viên y năm nhất, từ 18 tuổi, tham gia nghiên cứu gốc.|
|Phơi nhiễm|Không ăn sáng hằng ngày gồm hai mức gốc thường xuyên và thỉnh thoảng. Mức tham chiếu là hằng ngày.|
|Kết cục|FGID = 1 nếu có FD hoặc IBS theo biến đã mã hóa từ tiêu chí Rome IV của nghiên cứu gốc. Người có cả hai được tính một lần. GERD được phân tích riêng.|
|Biến hiệu chỉnh|Tiền sử H. pylori, không hoạt động ngoại khóa, ngủ sau nửa đêm, chất lượng ngủ kém, GAD-7 ≥ 10 và PHQ-9 ≥ 10.|

### 3.2. Tiền xử lý

Bảng nguồn có 400 dòng và 91 cột. Nhóm bỏ 8 cột không tên và một cột trùng nội dung, chuẩn hóa khoảng trắng trong mã bản ghi, đối chiếu BMI và tổng điểm GAD-7, PHQ-9, rồi giữ 25 biến trong tệp phân tích. Các ô về thời lượng hoặc tần suất có thể trống khi câu hỏi triệu chứng tương ứng không áp dụng.

Hai bản ghi có cùng mã nhưng có thông tin khác nhau được giữ trong mẫu chính, đánh dấu phân biệt và loại đồng thời trong một phân tích độ nhạy. Một mục PHQ-9 còn trống được gán 0 vì tổng đã ghi và cả tám mục còn lại đều bằng 0. Ngưỡng PHQ-9 ≥ 10 của bản ghi đó giữ nguyên sau đối chiếu.

Mẫu chính gồm 397 bản ghi. Một trường hợp tuổi trên 22 và hai trường hợp BMI trên 36,85 kg/m² bị loại theo quy tắc phân tích của nhóm. Ngưỡng BMI là Q3 + 3 × IQR. Nhật ký ghi đây là giá trị vượt ngưỡng, chưa có bằng chứng là lỗi nhập. Nhóm kiểm tra kết quả khi dùng đủ 400 bản ghi.

### 3.3. Phân tích thống kê

Tỷ lệ và KTC 95% được tính theo Wilson. Nhóm dùng Pearson Chi-square không hiệu chỉnh cho bảng 2 × 2, kiểm tra tính độc lập ở cấp bản ghi và tần số kỳ vọng, đồng thời tính thống kê Yates và Fisher để đối chiếu. Nhóm báo cáo chênh lệch tỷ lệ với KTC Newcombe, OR thô và hệ số Phi. Bảng ba mức và kiểm định xu hướng Cochran–Armitage là phân tích bổ sung.

Hồi quy logistic đa biến luôn giữ biến ăn sáng. Các biến ứng viên được xem xét theo tài liệu và đưa vào mô hình theo ngưỡng p thô < 0,20 ở bước sàng lọc. Hiệu chỉnh Holm được trình bày riêng cho bước thăm dò. Nhóm dùng VIF, kiểm định Hosmer–Lemeshow và khoảng cách Cook để rà mô hình, sau đó đối chiếu logistic Firth trên cùng cấu hình. Phân tích dùng các notebook Python đi kèm để ước lượng mối liên quan.



## 4. Kết quả

### 4.1. Phân bố kết cục và kết quả Chi-square

Trên 397 bản ghi, 41 người có FGID (10,3%, KTC 95% 7,7–13,7%). Có 26 người có FD, 22 người có IBS và 7 người có đồng thời hai kết cục. Tuổi trung vị là 19 và nữ chiếm 38,0%. Với đủ 400 bản ghi, có 41 trường hợp FGID (10,25%).

**Bảng 1. Số quan sát, số kỳ vọng trong ngoặc và tỷ lệ FGID theo hàng.**

|Thói quen ăn sáng|Không FGID|Có FGID|Tổng|Tỷ lệ FGID|
|---|---|---|---|---|
|Hằng ngày|202 (198,2)|19 (22,8)|221|8,6%|
|Không hằng ngày|154 (157,8)|22 (18,2)|176|12,5%|
|Tổng|356|41|397|10,3%|

Tần số kỳ vọng nhỏ nhất là 18,18. Pearson Chi-square cho χ²(1) = 1,611 và p = 0,204. Kết quả của Yates (p = 0,270) và Fisher (p = 0,246) nhất quán với kiểm định chính. Phi = 0,064. Chênh lệch tỷ lệ 3,9 điểm phần trăm (KTC 95% −2,1 đến 10,4) và OR thô 1,52 (0,79–2,91) đều còn bất định. Khi tách ba mức, tỷ lệ là 8,6%, 12,5% và 12,5%, với p = 0,447 và p xu hướng = 0,251.

### 4.2. Hồi quy logistic đa biến

**Bảng 2. Ước lượng từ mô hình logistic thông thường với 397 bản ghi.**

|Biến|OR hiệu chỉnh|KTC 95%|p|
|---|---|---|---|
|Ăn sáng không hằng ngày|1,09|0,52–2,25|0,825|
|Tiền sử H. pylori|2,19|0,73–6,58|0,164|
|Không hoạt động ngoại khóa|1,80|0,83–3,90|0,134|
|Ngủ sau nửa đêm|2,40|1,08–5,30|0,031|
|Chất lượng ngủ kém|0,79|0,35–1,79|0,572|
|GAD-7 ≥ 10|1,09|0,33–3,56|0,889|
|PHQ-9 ≥ 10|5,63|2,18–14,53|< 0,001|

OR hiệu chỉnh của biến ăn sáng gần 1 và KTC còn rộng. PHQ-9 ≥ 10 có OR lớn nhất trong các biến đã đưa vào mô hình. Ngủ sau nửa đêm có p = 0,031 trong mô hình và p Holm = 0,086 ở bước thăm dò đơn biến. Hai p-value trả lời các câu hỏi khác nhau. Kết quả về giờ ngủ được diễn giải thận trọng.



## 4. Kết quả (tiếp)

### 4.3. Kiểm tra và so sánh hai cách ước lượng

Mẫu có 41 ca FGID cho 7 hệ số dốc (EPV 5,9), vì vậy mô hình có thể cho ước lượng kém ổn định. VIF nằm trong khoảng 1,02–1,42. Hosmer–Lemeshow cho χ²(8) = 11,76, p = 0,162. Kiểm định này nhạy với cách chia nhóm và chỉ phản ánh một khía cạnh của độ phù hợp trong mẫu. Giá trị Cook lớn nhất là 0,044. Sau khi bỏ 5 điểm ảnh hưởng lớn nhất, OR của ăn sáng là 0,97 (KTC 95% 0,45–2,10).

**Bảng 3. Độ nhạy của OR cho nhóm ăn sáng không hằng ngày.**

|Phân tích|OR|KTC 95%|p|
|---|---|---|---|
|Logistic thông thường, n = 397|1,09|0,52–2,25|0,825|
|Logistic Firth, n = 397|1,09|0,54–2,21|0,814|
|Giữ đủ 400 bản ghi|1,08|0,52–2,24|0,833|
|Bỏ hai bản ghi trùng mã, n = 395|1,09|0,53–2,26|0,810|
|Bộ biến hiệu chỉnh theo y văn|1,15|0,56–2,37|0,702|
|Bỏ 5 điểm ảnh hưởng lớn nhất|0,97|0,45–2,10|0,937|
|Chỉ hiệu chỉnh giới|1,47|0,76–2,84|0,253|

Hai cách ước lượng logistic cho OR gần như nhau với cùng số bản ghi và cùng bộ biến. Nhóm trình bày logistic thông thường làm kết quả chính để đối chiếu với bài nguồn, còn Firth kiểm tra độ nhạy với số ca FGID ít. Các phân tích riêng cho FD, IBS và GERD cho OR lần lượt 0,76, 1,26 và 0,40, với mọi KTC 95% đều chứa 1. Trên 400 bản ghi, Pearson Chi-square cho p = 0,200.

## 5. Thảo luận

### 5.1. Giải thích kết quả chính

Tỷ lệ FGID trong mẫu quan sát cao hơn 3,9 điểm phần trăm ở nhóm ăn sáng không hằng ngày. Sau hiệu chỉnh, OR giảm từ 1,52 xuống 1,09. Trong các mô hình đối chiếu từng nhóm biến, khi thêm nhóm biến giấc ngủ, OR còn 1,20. Người ăn sáng không hằng ngày cũng báo ngủ sau nửa đêm nhiều hơn (68,8% so với 45,2%). Các biến có thể cùng phản ánh lịch sinh hoạt. Sự thay đổi OR khi hiệu chỉnh còn có thể do đặc tính của OR, nên không thể dùng riêng mức giảm này để xác định biến nào gây nhiễu hoặc là trung gian.

### 5.2. Đối chiếu với nghiên cứu trước

N28 dùng cùng nguồn dữ liệu với Tran và cộng sự. Hai phân tích cho ước lượng gần nhau với PHQ-9 ≥ 10 và giờ ngủ sau nửa đêm, nên đây là sự nhất quán trên cùng nguồn, chưa phải kiểm chứng độc lập [1]. Phân tích N28 bổ sung định lượng chênh lệch tỷ lệ và OR hiệu chỉnh riêng cho ăn sáng.



## 5. Thảo luận (tiếp)

Yamamoto và cộng sự đo bỏ bữa sáng và dùng FD theo Rome III. N28 đo ăn sáng không hằng ngày và dùng FGID gồm FD hoặc IBS theo Rome IV. Sự khác nhau về quần thể, thang đo, kết cục và độ chính xác hạn chế so sánh trực tiếp [2]. Tổng quan của Ostadsharif và cộng sự ghi nhận OR gộp 0,52 (KTC 95% 0,32–0,86) cho tần suất bữa ăn cao hơn và FD, dựa trên hai nghiên cứu trong phân tích này. Kết quả đó đặt bữa ăn trong bối cảnh chế độ ăn chung và chưa trả lời riêng câu hỏi ăn sáng của N28 [4].

### 5.3. Hạn chế và khả năng diễn giải

Mẫu lấy ở một trường và tại một thời điểm. Tần suất ăn sáng tự khai chỉ có ba mức nên khó tách số ngày ăn, giờ ăn và thành phần bữa sáng. Thiết kế cắt ngang chưa xác định thứ tự giữa phơi nhiễm và kết cục. Triệu chứng có thể ảnh hưởng lại đến thói quen ăn. Cỡ mẫu hiệu dụng cho hồi quy bị giới hạn bởi 41 ca, việc sàng lọc biến bằng p thô làm kết quả hiệu chỉnh mang tính thăm dò, và dữ liệu không giải quyết được các yếu tố gây nhiễu chưa đo.

Loại ba bản ghi có thể làm thay đổi quần thể đích vì tuổi và BMI vẫn có thể là giá trị có thật. Kết quả mẫu đủ 400 được trình bày để người đọc đánh giá mức ảnh hưởng của lựa chọn đó. Bản ghi trùng mã cũng làm tính độc lập chưa được xác minh tuyệt đối. Phân tích loại hai bản ghi giúp đánh giá độ nhạy với điểm này.

## 6. Kết luận

Trong 397 sinh viên y năm nhất, 41 người có FGID. Tỷ lệ quan sát là 12,5% ở nhóm ăn sáng không hằng ngày và 8,6% ở nhóm hằng ngày. Pearson Chi-square (p = 0,204), logistic hiệu chỉnh (OR 1,09, KTC 95% 0,52–2,25) và Firth cùng cho thấy dữ liệu chưa đủ bằng chứng về mối liên quan trong mẫu nghiên cứu. Kết quả về PHQ-9 và giờ ngủ đáng được kiểm chứng ở một mẫu độc lập. Nếu thu thập dữ liệu tiếp theo, có thể đo số ngày ăn sáng mỗi tuần và theo dõi triệu chứng theo thời gian.

## Đạo đức và khả năng tái lập

Tran và cộng sự báo cáo đã có đồng thuận bằng văn bản và phê duyệt đạo đức số 227/DHYD-HDDD. N28 chỉ phân tích lại tệp bổ sung công khai [1, 3]. Các tệp làm sạch, notebook, nhật ký xử lý và bảng thống kê đi kèm là căn cứ kiểm tra số liệu.

## Bằng chứng bổ sung cho C04 và C05

### C04

- Logistic đa biến, dòng MDD: OR hiệu chỉnh 5,63 (KTC 95% 2,18–14,53). [Bảng logistic](tables/t07_logistic_main.csv)
- Sàng lọc đơn biến, dòng MDD: p Holm khoảng 0,000119. [Bảng sàng lọc và hiệu chỉnh Holm](tables/t06_screening.csv)

### C05

- Logistic đa biến, dòng Sleep_timing: OR hiệu chỉnh 2,40 (KTC 95% 1,08–5,30), p = 0,031. [Bảng logistic](tables/t07_logistic_main.csv)
- Sàng lọc đơn biến, dòng Sleep_timing: p Holm khoảng 0,086. Kết quả này mang tính thăm dò. [Bảng sàng lọc và hiệu chỉnh Holm](tables/t06_screening.csv)

## Tài liệu tham khảo

1. Tran TTT, Luu MN, Tran LL, Nguyen D, Quach DT, Hiyama T. Association of mental health conditions and functional gastrointestinal disorders among Vietnamese new-entry medical students. PLOS ONE. 2023. https://doi.org/10.1371/journal.pone.0289123

2. Yamamoto Y và cs. Association Between Eating Behavior, Frequency of Meals, and Functional Dyspepsia in Young Japanese Population. J Neurogastroenterol Motil. 2022. https://doi.org/10.5056/jnm21146

3. Tran và cs. S1 Data, tệp XLSX đính kèm bài báo. https://doi.org/10.1371/journal.pone.0289123.s002

4. Ostadsharif N và cs. Association between dietary habits and risk of functional dyspepsia. J Health Popul Nutr. 2026. https://doi.org/10.1186/s41043-025-01223-4
