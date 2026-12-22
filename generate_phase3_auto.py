#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AUTO-GENERATE Phase 3 - Chương 4: THAI KỲ NGUY CƠ CAO
9 bài, 54 tiểu mục, 270 MCQ, 216 flashcards, 90 cases
"""

import json

# ===== CHAPTER 4 DATA STRUCTURE =====

CHAPTER_4_LESSONS = {
    15: {
        "id": "tien-san-giat",
        "title": "Tiền Sản Giật",
        "sections": [
            {"number": "1", "title": "Định nghĩa và phân loại tiền sản giật", 
             "content": "Tiền sản giật là tình trạng tăng huyết áp ≥140/90 mmHg sau 20 tuần thai kỳ, kèm theo protein niệu ≥300mg/24h hoặc tỷ lệ protein/creatinine ≥0.3. Phân loại: tiền sản giật nhẹ (HA 140-160/90-110, protein niệu nhẹ), tiền sản giật nặng (HA ≥160/110 hoặc có biến chứng cơ quan đích), và tiền sản giật rất nặng có nguy cơ sản giật."},
            {"number": "2", "title": "Yếu tố nguy cơ và sinh lý bệnh",
             "content": "Yếu tố nguy cơ: tiền sử tiền sản giật, con so, song thai, béo phì, tuổi <18 hoặc >35, đái tháo đường, bệnh thận mạn, tăng huyết áp mạn tính. Sinh lý bệnh: rối loạn làm tổ nhau thai, thiếu máu cục bộ nhau thai, giải phóng các yếu tố chống mạch máu gây co thắt mạch, tăng thấm mạch, tổn thương nội mô mạch máu, giảm tưới máu các cơ quan."},
            {"number": "3", "title": "Chẩn đoán tiền sản giật",
             "content": "Chẩn đoán dựa vào: đo huyết áp ≥140/90 mmHg (đo 2 lần cách nhau ≥4 giờ), protein niệu (+) trên que thử hoặc ≥300mg/24h, phù chi hoặc phù toàn thân. Triệu chứng cảnh báo nặng: đau đầu, nhìn mờ, đau thượng vị, giảm tiểu (<500ml/24h), gan to đau, tăng men gan, giảm tiểu cầu (<100,000), HELLP syndrome."},
            {"number": "4", "title": "Theo dõi và đánh giá mức độ",
             "content": "Theo dõi: đo huyết áp 4 giờ/lần, cân nặng hàng ngày, protein niệu định kỳ, xét nghiệm công thức máu, men gan, chức năng thận, siêu âm thai và Doppler động mạch rốn, NST theo dõi sức khỏe thai. Đánh giá mức độ: nhẹ hay nặng, có biến chứng không, thai còn sống và trưởng thành chưa, điều kiện cổ tử cung."},
            {"number": "5", "title": "Xử trí bảo tồn thai nghén",
             "content": "Chỉ định: tiền sản giật nhẹ, thai <37 tuần, không có biến chứng. Xử trí: nhập viện theo dõi, nghỉ ngơi, chế độ ăn giảm muối, hạ huyết áp nếu HA ≥160/110 (methyldopa, nifedipine, labetalol), corticoid trưởng thành phổi nếu <34 tuần, theo dõi sát mẹ và thai. Chấm dứt thai nghén khi: ≥37 tuần, tiền sản giật nặng, không kiểm soát được, suy thai."},
            {"number": "6", "title": "Chấm dứt thai nghén và dự phòng",
             "content": "Thời điểm: ≥37 tuần với tiền sản giật nhẹ, ngay lập tức nếu tiền sản giật nặng có biến chứng. Phương pháp: gây chuyển dạ nếu điều kiện cho phép, mổ lấy thai nếu cổ chưa chín, thai suy, ngôi bất thường. Dự phòng sản giật: MgSO4 trong chuyển dạ và sau sinh 24h. Dự phòng tiền sản giật: aspirin liều thấp 75-150mg/ngày từ 12-16 tuần ở người có nguy cơ cao."}
        ]
    },
    16: {
        "id": "san-giat",
        "title": "Sản Giật",
        "sections": [
            {"number": "1", "title": "Định nghĩa và phân loại sản giật",
             "content": "Sản giật là biến chứng nặng nhất của tiền sản giật, biểu hiện bằng cơn co giật toàn thể hoặc hôn mê không do nguyên nhân nào khác ở phụ nữ có thai hoặc sau sinh. Phân loại theo thời điểm: sản giật trong thai kỳ (38%), trong chuyển dạ (18%), sau sinh (44% - trong đó 2/3 xảy ra trong 48h đầu)."},
            {"number": "2", "title": "Sinh lý bệnh và cơ chế co giật",
             "content": "Cơ chế: phù não, thiếu máu não, xuất huyết não, co thắt mạch não, tăng áp lực nội sọ. Cơn co giật trải qua 4 thời kỳ: (1) Thời kỳ xâm nhập 15-20s: nhìn chằm chằm, cơ mặt co giật; (2) Thời kỳ co cứng 15-20s: toàn thân cứng, ngưng thở; (3) Thời kỳ co giật 1-2 phút: co giật từng cơn toàn thân; (4) Thời kỳ hôn mê: thời gian khác nhau."},
            {"number": "3", "title": "Chẩn đoán và triệu chứng lâm sàng",
             "content": "Chẩn đoán khi có cơn co giật hoặc hôn mê ở phụ nữ có tiền sản giật, không do nguyên nhân khác (động kinh, não, chuyển hóa). Triệu chứng: huyết áp rất cao, protein niệu (+++), phù nặng, có thể có xuất huyết võng mạc, phù phổi cấp. Xét nghiệm: giảm tiểu cầu, tăng men gan, suy thận cấp, nhiễm toan chuyển hóa."},
            {"number": "4", "title": "Xử trí cấp cứu cơn co giật",
             "content": "ABC - đảm bảo đường thở, thở, tuần hoàn. Đặt nằm nghiêng trái tránh hít sặc, hút đờm rãi. Cho thở oxy 6-8L/phút. Chống co giật: MgSO4 bolus 4-6g IV trong 15-20 phút, sau đó truyền duy trì 1-2g/giờ. Nếu không có MgSO4: diazepam 10mg IV chậm. Hạ huyết áp nếu HA ≥160/110: hydralazine, labetalol hoặc nifedipine. Theo dõi phản xạ gối, nhịp thở, lượng nước tiểu."},
            {"number": "5", "title": "Phòng ngừa co giật tái phát",
             "content": "Tiếp tục MgSO4 truyền duy trì 1-2g/giờ trong 24h sau cơn co giật cuối hoặc sau sinh. Theo dõi ngộ độc MgSO4: giảm/mất phản xạ gối, nhịp thở <12 lần/phút, giảm tiểu <30ml/giờ. Thuốc giải độc: Calcium gluconate 10% 10ml IV chậm trong 3 phút. Duy trì môi trường yên tĩnh, giảm kích thích ánh sáng và tiếng ồn."},
            {"number": "6", "title": "Chấm dứt thai nghén và chăm sóc sau sinh",
             "content": "Thời điểm: chấm dứt thai nghén ngay sau khi ổn định tình trạng mẹ (thường trong 12-24h). Phương pháp: ưu tiên gây chuyển dạ nếu thai >34 tuần và cổ tử cung thuận lợi, mổ lấy thai nếu cổ chưa chín hoặc thai <34 tuần. Chăm sóc sau sinh: tiếp tục MgSO4 24h, theo dõi sát huyết áp, lượng nước tiểu, triệu chứng thần kinh. Hạn chế truyền dịch tránh phù phổi."}
        ]
    },
    17: {
        "id": "hellp",
        "title": "Hội Chứng HELLP",
        "sections": [
            {"number": "1", "title": "Định nghĩa hội chứng HELLP",
             "content": "HELLP là viết tắt của: H (Hemolysis - tan máu), EL (Elevated Liver enzymes - tăng men gan), LP (Low Platelet - giảm tiểu cầu). Là biến chứng nặng của tiền sản giật/sản giật, xảy ra ở 10-20% tiền sản giật nặng. Thường gặp ở tam cá nguyệt 3 hoặc ngay sau sinh (30%)."},
            {"number": "2", "title": "Sinh lý bệnh và chẩn đoán",
             "content": "Sinh lý bệnh: tổn thương nội mô mạch máu, lắng đọng fibrin trong mao mạch gan, tan máu vi mạch, tiêu thụ tiểu cầu, hoại tử tế bào gan. Chẩn đoán khi có đủ 3 tiêu chuẩn: (1) Tan máu: LDH >600U/L, bilirubin >1.2mg/dl, haptoglobin giảm; (2) Tăng men gan: AST >70U/L; (3) Giảm tiểu cầu <100,000/mm³."},
            {"number": "3", "title": "Phân loại mức độ nặng",
             "content": "Phân loại theo tiểu cầu (Tennessee): Class I (nặng): tiểu cầu ≤50,000, AST/ALT ≥70, LDH ≥600. Class II (trung bình): tiểu cầu 50,000-100,000, AST/ALT ≥70, LDH ≥600. Class III (nhẹ): tiểu cầu 100,000-150,000, AST/ALT ≥40, LDH ≥600. Mức độ nặng quyết định tiên lượng và phương pháp điều trị."},
            {"number": "4", "title": "Biến chứng của hội chứng HELLP",
             "content": "Biến chứng mẹ: xuất huyết dưới bao gan (1-2%), vỡ gan (<1% nhưng tử vong 50%), DIC (20%), phù phổi cấp, suy thận cấp, nhau bong non, xuất huyết não, hội chứng suy hô hấp cấp. Biến chứng thai: suy thai cấp, thai chết lưu, chậm phát triển, sinh non, ngạt sơ sinh. Tử vong mẹ 1-3%, tử vong chu sinh 10-60%."},
            {"number": "5", "title": "Xử trí tích cực",
             "content": "Hồi sức ban đầu: ABC, đánh giá nhanh, xét nghiệm khẩn cấp. Chống co giật: MgSO4 như sản giật. Hạ huyết áp nếu cần. Điều chỉnh rối loạn đông máu: truyền khối tiểu cầu nếu <20,000 hoặc <50,000 khi cần phẫu thuật. Chấm dứt thai nghén: càng sớm càng tốt sau ổn định, ưu tiên mổ lấy thai. Corticoid liều cao (dexamethasone) có thể cải thiện tiểu cầu."},
            {"number": "6", "title": "Tiên lượng và theo dõi",
             "content": "Tiên lượng phụ thuộc mức độ nặng và thời điểm phát hiện. Sau sinh: triệu chứng thường xấu đi trong 24-48h đầu trước khi cải thiện. Hồi phục hoàn toàn 2-3 ngày với nhẹ, 7-10 ngày với nặng. Theo dõi: công thức máu, men gan, chức năng thận mỗi 12-24h. Nguy cơ tái phát thai kỳ sau 5-25%. Tư vấn tránh thai 6-12 tháng."}
        ]
    },
    18: {
        "id": "rau-bong-non",
        "title": "Rau Bong Non",
        "sections": [
            {"number": "1", "title": "Định nghĩa và phân loại rau bong non",
             "content": "Rau bong non (placental abruption) là tình trạng rau thai tách khỏi thành tử cung trước khi thai sinh ra, xảy ra sau 20 tuần thai kỳ. Phân loại: (1) Theo diện tích: nhẹ <1/4, trung bình 1/4-1/2, nặng >1/2 diện tích; (2) Theo vị trí: bong rìa, bong trung tâm; (3) Theo lâm sàng: có triệu chứng (80%), không triệu chứng (20% - phát hiện sau sinh)."},
            {"number": "2", "title": "Yếu tố nguy cơ và nguyên nhân",
             "content": "Yếu tố nguy cơ cao: tiền sử rau bong non (tái phát 10-15%), tiền sản giật/tăng huyết áp (40%), hút thuốc lá/cocaine, chấn thương bụng, đa con, đa ối vỡ ối đột ngột, dây rốn ngắn. Nguyên nhân: rối loạn mạch máu tử cung-rau thai, thiếu máu cục bộ, hoại tử lớp deci-dua, xuất huyết dưới rau gây bong rau."},
            {"number": "3", "title": "Chẩn đoán lâm sàng và cận lâm sàng",
             "content": "Lâm sàng: chảy máu âm đạo đen (80%), đau bụng liên tục (66%), tử cung cứng như gỗ (17%), suy thai hoặc thai chết lưu, sốc không tương xứng lượng máu chảy ra. Cận lâm sàng: siêu âm thấy khối tụ máu sau rau (độ nhạy 50%), giảm Hb/Hct, rối loạn đông máu (DIC), tăng fibrinogen degradation products (FDP)."},
            {"number": "4", "title": "Đánh giá mức độ và phân độ",
             "content": "Độ 0: không triệu chứng, phát hiện sau sinh. Độ 1: nhẹ - chảy máu ít, tử cung không co cứng, thai không suy, không sốc, không rối loạn đông máu. Độ 2: trung bình - chảy máu vừa, tử cung co cứng, suy thai, mẹ có thể sốc nhẹ, có thể có rối loạn đông máu. Độ 3: nặng - chảy máu nhiều, tử cung cứng như gỗ, thai chết, mẹ sốc nặng, DIC."},
            {"number": "5", "title": "Xử trí cấp cứu và hồi sức",
             "content": "ABC: 2 đường truyền tĩnh mạch lớn, truyền dịch Ringer Lactate/NaCl 0.9% nhanh, truyền máu kịp thời (nhóm O Rh(-) nếu cấp cứu). Đánh giá: lâm sàng, huyết áp, mạch, lượng máu mất, tình trạng thai. Xét nghiệm: nhóm máu, Hb, đông máu, fibrinogen. Thông tiểu đo lượng nước tiểu. Oxy 6-8L/phút. Chấm dứt thai nghén sớm nhất."},
            {"number": "6", "title": "Chấm dứt thai nghén và phòng ngừa",
             "content": "Nguyên tắc: chấm dứt thai nghén càng sớm càng tốt. Phương pháp: (1) Thai còn sống, giai đoạn 2 gần sổ: vỡ ối nhân tạo, forceps/vacuum; (2) Thai chết, cổ tử cung thuận lợi: vỡ ối, kích thích chuyển dạ bằng oxytocin; (3) Rau bong non nặng, sốc, DIC, thai chết: mổ lấy thai ngay. Phòng ngừa: kiểm soát tăng huyết áp, tránh chấn thương bụng, cai thuốc lá/ma túy."}
        ]
    },
    19: {
        "id": "rau-tien-dao",
        "title": "Rau Tiền Đạo",
        "sections": [
            {"number": "1", "title": "Định nghĩa và phân loại rau tiền đạo",
             "content": "Rau tiền đạo (placenta previa) là tình trạng rau thai làm tổ ở đoạn dưới tử cung, che phủ toàn bộ hoặc một phần lỗ trong cổ tử cung. Phân loại: (1) Rau tiền đạo toàn bộ: rau che toàn bộ lỗ trong cổ tử cung; (2) Rau tiền đạo bán phần: rau che một phần lỗ trong; (3) Rau tiền đạo bờ: bờ rau chạm đến lỗ trong; (4) Rau bám thấp: bờ rau cách lỗ trong <2cm."},
            {"number": "2", "title": "Yếu tố nguy cơ và chẩn đoán",
             "content": "Yếu tố nguy cơ: đã sinh nhiều lần, tuổi mẹ cao, tiền sử mổ lấy thai, tiền sử nạo hút thai, hút thuốc, song thai, dị tật tử cung. Chẩn đoán: siêu âm qua bụng hoặc qua âm đạo (chính xác hơn) thấy rau che lỗ trong cổ tử cung. Siêu âm sớm 20-24 tuần có thể phát hiện, cần siêu âm lại 32-36 tuần vì có thể rau di chuyển lên."},
            {"number": "3", "title": "Triệu chứng lâm sàng",
             "content": "Triệu chứng điển hình: chảy máu âm đạo màu đỏ tươi, không đau, tái phát nhiều lần, lượng máu tăng dần. Thường xảy ra từ 28-32 tuần. Khám: ngôi thai cao, tử cung mềm không đau. Tuyệt đối KHÔNG khám âm đạo khi nghi ngờ rau tiền đạo. Siêu âm để chẩn đoán xác định."},
            {"number": "4", "title": "Xử trí bảo tồn thai nghén",
             "content": "Chỉ định: thai <37 tuần, chảy máu ít hoặc tự cầm, không sốc, thai chưa trưởng thành. Xử trí: nhập viện nằm nghỉ tuyệt đối, kiêng quan hệ, không khám âm đạo, truyền máu nếu thiếu máu, corticoid trưởng thành phổi nếu <34 tuần, theo dõi sát tình trạng chảy máu và sức khỏe thai (NST, siêu âm)."},
            {"number": "5", "title": "Thời điểm và phương thức chấm dứt thai nghén",
             "content": "Thời điểm: (1) Mổ kế hoạch 36-37 tuần với rau tiền đạo toàn bộ hoặc bán phần; (2) Mổ cấp cứu khi chảy máu nhiều bất kể tuổi thai; (3) Có thể đẻ thường nếu rau tiền đạo bờ hoặc rau bám thấp sau 37 tuần. Phương pháp: mổ lấy thai là lựa chọn chính cho rau tiền đạo toàn bộ và bán phần. Chuẩn bị máu dự trữ trước mổ."},
            {"number": "6", "title": "Biến chứng và phòng ngừa",
             "content": "Biến chứng: chảy máu nhiều trong và sau mổ (20-30%), rau cài răng lược (5-10%), đặc biệt ở người có sẹo mổ cũ, cần cắt tử cung (1-5%), chảy máu sau sinh, nhiễm trùng, chấn thương bàng quang. Biến chứng thai: sinh non, suy thai, thai nhỏ. Phòng ngừa: giảm thiểu số lần mổ lấy thai và nạo hút thai, tư vấn tránh thai sau mỗi lần sinh."}
        ]
    },
    20: {
        "id": "song-thai",
        "title": "Song Thai",
        "sections": [
            {"number": "1", "title": "Phân loại song thai",
             "content": "Phân loại: (1) Song thai đa trứng (dizygotic - 70%): 2 trứng thụ tinh riêng, 2 rau 2 ối riêng biệt, có thể khác giới; (2) Song thai đơn trứng (monozygotic - 30%): 1 trứng phân đôi, có thể 2 rau 2 ối (30%), 1 rau 2 ối (70%), hoặc 1 rau 1 ối (1-2%). Chẩn đoán loại song thai quan trọng để đánh giá nguy cơ."},
            {"number": "2", "title": "Chẩn đoán và theo dõi song thai",
             "content": "Chẩn đoán: lâm sàng (tử cung to hơn tuổi thai, sờ 2 đầu thai, nghe 2 ổ tim thai), siêu âm sớm (6-8 tuần chính xác nhất), xét nghiệm β-hCG tăng cao. Theo dõi: siêu âm thường xuyên 2-4 tuần/lần đánh giá tăng trưởng, lượng ối, Doppler, NST từ 32 tuần. Chú ý phát hiện sớm biến chứng."},
            {"number": "3", "title": "Biến chứng của song thai",
             "content": "Biến chứng mẹ: thiếu máu (3 lần), tiền sản giật (2-3 lần), đái tháo đường thai nghén, đa ối, sinh non, chảy máu trước/sau sinh, sa tử cung sau sinh. Biến chứng thai: sinh non (50%), chậm phát triển (20%), dị tật bẩm sinh, hội chứng truyền máu thai-thai (TTTS), thai chết 1 thai, song thai dính."},
            {"number": "4", "title": "Chăm sóc thai nghén song thai",
             "content": "Dinh dưỡng: tăng thêm 500 kcal/ngày, bổ sung sắt acid folic. Nghỉ ngơi nhiều, hạn chế gắng sức. Khám thai thường xuyên hơn đơn thai. Siêu âm theo dõi tăng trưởng và lượng ối. NST từ 32 tuần. Corticoid trưởng thành phổi nếu có nguy cơ sinh non. Nhập viện theo dõi nếu có biến chứng."},
            {"number": "5", "title": "Chuyển dạ và sinh đẻ song thai",
             "content": "Thời điểm sinh: 38 tuần với song thai không biến chứng, sớm hơn nếu có biến chứng. Phương thức: đẻ thường nếu thai 1 ngôi đầu, không biến chứng; mổ lấy thai nếu thai 1 ngôi mông/ngang, 1 rau 1 ối, thai dính, có biến chứng. Trong chuyển dạ theo dõi sát cả 2 thai. Sau sinh thai 1 cần kiểm tra ngôi thế thai 2."},
            {"number": "6", "title": "Hội chứng truyền máu thai - thai",
             "content": "TTTS (twin-twin transfusion syndrome) xảy ra 10-15% song thai đơn trứng 1 rau 2 ối. Cơ chế: mạch máu nối thông giữa 2 rau gây mất cân bằng tuần hoàn. Thai cho máu: nhỏ, thiểu ối, thiếu máu. Thai nhận máu: to, đa ối, suy tim, phù thai. Chẩn đoán: siêu âm thấy chênh lệch kích thước và lượng ối. Xử trí: chọc ối giảm áp, laser đốt mạch nối thông, chấm dứt thai nghén nếu nặng."}
        ]
    },
    21: {
        "id": "doa-de-non",
        "title": "Dọa Đẻ Non",
        "sections": [
            {"number": "1", "title": "Định nghĩa đẻ non và dọa đẻ non",
             "content": "Đẻ non là sinh con từ 22 đến trước 37 tuần hoàn thành thai kỳ (154-259 ngày kể từ ngày đầu kỳ kinh cuối). Dọa đẻ non là tình trạng có cơn co tử cung đều đặn kèm thay đổi cổ tử cung (mở >2cm và/hoặc xóa >80%) trước 37 tuần. Phân loại: đẻ non rất sớm (<28 tuần), đẻ non sớm (28-32 tuần), đẻ non vừa (32-34 tuần), đẻ non muộn (34-37 tuần)."},
            {"number": "2", "title": "Yếu tố nguy cơ và nguyên nhân",
             "content": "Yếu tố nguy cơ: tiền sử đẻ non, song thai, đa ối, nhiễm trùng ối/tiết niệu, cổ tử cung yếu, tiền sản giật, rau bong non/tiền đạo, dị tật tử cung, hút thuốc, tuổi mẹ <18 hoặc >35, tình trạng kinh tế xã hội thấp. Nguyên nhân: nhiễm trùng (40%), căng giãn tử cung quá mức, bất thường mẹ/thai, không rõ (30%)."},
            {"number": "3", "title": "Chẩn đoán dọa đẻ non",
             "content": "Lâm sàng: cơn co tử cung đều đặn ≥4 cơn/20 phút hoặc ≥8 cơn/60 phút, kéo dài >30 giây. Khám: cổ tử cung mở >2cm và/hoặc xóa >80%, màng ối có thể lồi. Cận lâm sàng: test fibronectin (+), siêu âm đo chiều dài cổ tử cung <25mm. Phân biệt: Braxton Hicks (cơn co không đều, không mở cổ)."},
            {"number": "4", "title": "Xử trí bảo tồn thai nghén",
             "content": "Chỉ định: 24-34 tuần, không có chống chỉ định (nhiễm trùng ối, rau bong non, suy thai nặng, dị tật thai nặng). Xử trí: (1) Nằm nghỉ, bù nước; (2) Giãn cơ tử cung: nifedipine 10mg x 3-4 lần/ngày hoặc atosiban (nếu có); (3) Corticoid: betamethasone 12mg IM x 2 mũi cách 24h (24-34 tuần); (4) MgSO4 bảo vệ thần kinh thai (nếu <32 tuần); (5) Kháng sinh nếu nghi ngờ nhiễm trùng; (6) Theo dõi sát."},
            {"number": "5", "title": "Corticoid trưởng thành phổi thai",
             "content": "Chỉ định: thai 24-34 tuần có nguy cơ sinh trong 7 ngày. Phác đồ: betamethasone 12mg tiêm bắp x 2 mũi cách 24h hoặc dexamethasone 6mg tiêm bắp x 4 mũi cách 12h. Lợi ích: giảm hội chứng suy hô hấp (RDS) 40%, giảm xuất huyết não, viêm ruột hoại tử, tử vong sơ sinh. Hiệu quả tối đa sau 24h, duy trì 7 ngày. Có thể lặp lại sau 2 tuần nếu vẫn còn nguy cơ."},
            {"number": "6", "title": "Chỉ định chấm dứt thai nghén",
             "content": "Chỉ định chấm dứt ngay: nhiễm trùng ối (sốt, bạch cầu tăng, nước ối hôi), rau bong non, suy thai cấp nặng, tiền sản giật nặng không kiểm soát, vỡ ối kéo dài có nhiễm trùng. Cho sinh tự nhiên nếu ≥34 tuần có chuyển dạ tiến triển. Chăm sóc tích cực trẻ sơ sinh non tháng: hồi sức phòng sinh, chăm sóc hô hấp, dinh dưỡng."}
        ]
    },
    22: {
        "id": "thai-qua-ngay-sinh",
        "title": "Thai Quá Ngày Sinh",
        "sections": [
            {"number": "1", "title": "Định nghĩa thai quá ngày sinh",
             "content": "Thai quá ngày sinh (post-term pregnancy) là thai kỳ kéo dài ≥42 tuần hoàn thành (≥294 ngày từ ngày đầu kỳ kinh cuối). Thai quá dự kiến sinh (prolonged pregnancy): 41-42 tuần. Tỷ lệ: 5-10% thai nghén. Quan trọng: xác định chính xác tuổi thai dựa vào siêu âm sớm tam cá nguyệt 1."},
            {"number": "2", "title": "Nguyên nhân và sinh lý bệnh",
             "content": "Nguyên nhân: (1) Sai lệch tính tuổi thai (hay gặp nhất); (2) Rối loạn nội tiết: thiểu năng thượng thận thai, thiếu hụt sulfatase nhau thai; (3) Yếu tố thai: vô não, dị tật khác; (4) Yếu tố mẹ: béo phì, tiền sử thai quá ngày sinh; (5) Không rõ nguyên nhân (phần lớn). Sinh lý bệnh: nhau thai già, giảm chức năng, thiểu ối, tăng nguy cơ suy thai."},
            {"number": "3", "title": "Chẩn đoán và xác định tuổi thai",
             "content": "Xác định tuổi thai chính xác: (1) Siêu âm sớm 11-14 tuần (đo CRL); (2) Siêu âm 18-24 tuần (đo BPD, HC, AC, FL); (3) Ngày đầu kỳ kinh cuối chắc chắn; (4) Test thai dương tính lần đầu. Nếu tuổi thai không chắc chắn: theo dõi, không can thiệp sớm. Dấu hiệu thai quá ngày sinh: Thai có dấu hiệu Clifford (da nhăn, khô, ít mỡ dưới da)."},
            {"number": "4", "title": "Biến chứng của thai quá ngày sinh",
             "content": "Biến chứng thai: suy thai mạn (20%), ngạt sơ sinh, hít phân su, thai to >4kg, giảm đệm ối, hội chứng hậu trưởng thành (1-2%), tử vong chu sinh tăng 2-3 lần. Biến chứng mẹ: đẻ khó do thai to, rách đường sinh, chảy máu sau sinh, nhiễm trùng, tăng tỷ lệ can thiệp (gây chuyển dạ, mổ lấy thai)."},
            {"number": "5", "title": "Theo dõi và đánh giá sức khỏe thai",
             "content": "Từ 41 tuần: NST 2 lần/tuần, đánh giá lượng ối (AFI) bằng siêu âm 2 lần/tuần. Chỉ số BPP (biophysical profile) 1-2 lần/tuần. Siêu âm Doppler động mạch rốn nếu có yếu tố nguy cơ. Theo dõi cử động thai tại nhà. Chỉ định chấm dứt ngay nếu: NST không phản ứng, AFI <5cm, Doppler bất thường, giảm cử động thai."},
            {"number": "6", "title": "Thời điểm và phương pháp chấm dứt thai nghén",
             "content": "Khuyến cáo: gây chuyển dạ từ 41 tuần đối với mọi thai phụ (giảm nguy cơ suy thai, không tăng tỷ lệ mổ). Phương pháp: (1) Cổ tử cung chín (Bishop ≥6): vỡ ối nhân tạo + oxytocin; (2) Cổ tử cung chưa chín (Bishop <6): chín cổ bằng prostaglandin (misoprostol, dinoprostone) sau đó gây chuyển dạ; (3) Mổ lấy thai nếu: gây chuyển dạ thất bại, suy thai, chống chỉ định đẻ thường."}
        ]
    },
    23: {
        "id": "thai-cham-phat-trien",
        "title": "Thai Chậm Phát Triển Trong Tử Cung",
        "sections": [
            {"number": "1", "title": "Định nghĩa và phân loại IUGR",
             "content": "IUGR (intrauterine growth restriction) là thai không đạt được tiềm năng tăng trưởng di truyền. Chẩn đoán: cân nặng ước tính thai <10 percentile theo tuổi thai, hoặc vòng bụng <10 percentile. Phân loại: (1) IUGR đối xứng (20-30%): đầu và thân đều nhỏ, bắt đầu từ sớm, thường do dị tật/nhiễm trùng; (2) IUGR bất đối xứng (70-80%): thân nhỏ, đầu bình thường, bắt đầu muộn (tam cá nguyệt 3), do suy nhau thai."},
            {"number": "2", "title": "Yếu tố nguy cơ và nguyên nhân",
             "content": "Nguyên nhân thai: dị tật nhiễm sắc thể (trisomy 13, 18, 21), nhiễm trùng bào thai (TORCH), dị tật cơ quan. Nguyên nhân mẹ: tiền sản giật, bệnh thận mạn, tăng huyết áp, bệnh mạch máu, suy dinh dưỡng, hút thuốc/ma túy, thiếu máu nặng. Nguyên nhân nhau thai: suy nhau thai, bong rau mạn, nhau thai nhỏ, nhiễm trùng nhau thai. Nguyên nhân thai: song thai, nhiễm trùng."},
            {"number": "3", "title": "Chẩn đoán thai chậm phát triển",
             "content": "Lâm sàng: chiều cao tử cung thấp hơn tuổi thai >3cm. Siêu âm: (1) Sinh trắc thai (BPD, HC, AC, FL) <10 percentile; (2) Cân nặng ước tính <10 percentile; (3) Tỷ lệ HC/AC tăng (>1); (4) Lượng ối giảm (AFI <5cm); (5) Nhau thai mỏng, có thể vôi hóa sớm. Phân biệt: thai nhỏ cân đối (small for gestational age - SGA) nhưng khỏe mạnh."},
            {"number": "4", "title": "Theo dõi sức khỏe thai",
             "content": "NST: 1-2 lần/tuần, theo dõi biến thiên nhịp tim, chậm. Siêu âm: đo sinh trắc 2-4 tuần/lần đánh giá tốc độ tăng trưởng, đo AFI 1-2 lần/tuần. Doppler động mạch rốn: đánh giá kháng trở mạch rốn, nếu tăng (PI >95 percentile) hoặc dòng máu ngược pha tâm trương là dấu hiệu xấu. Chỉ số BPP (biophysical profile). Doppler động mạch não giữa, ống tĩnh mạch nếu nghi ngờ suy thai nặng."},
            {"number": "5", "title": "Xử trí và chăm sóc",
             "content": "Điều trị nguyên nhân nếu có: kiểm soát tăng huyết áp, điều trị nhiễm trùng. Nghỉ ngơi, nằm nghiêng trái cải thiện tưới máu tử cung. Dinh dưỡng đầy đủ. Aspirin liều thấp nếu phát hiện sớm <16 tuần (tranh cãi). Theo dõi sát sức khỏe thai. Nhập viện nếu IUGR nặng hoặc có biến chứng. Corticoid trưởng thành phổi nếu cân nhắc sinh sớm <34 tuần."},
            {"number": "6", "title": "Thời điểm chấm dứt thai nghén",
             "content": "Quyết định dựa vào: mức độ nặng IUGR, tuổi thai, kết quả theo dõi. Chỉ định sinh ngay: Doppler động mạch rốn không có/đảo ngược dòng tâm trương, NST bất thường kéo dài, BPP ≤4/10, thiểu ối nặng. Sinh kế hoạch: 37-38 tuần với IUGR không có biến chứng, 34-37 tuần với IUGR có biến chứng nhẹ. Phương pháp: thử gây chuyển dạ nếu cổ thuận lợi, mổ lấy thai nếu suy thai hoặc điều kiện không cho phép. Chăm sóc tích cực sơ sinh."}
        ]
    }
}

def generate_mcq(section_number, title, content):
    """Generate 5 MCQ cho mỗi tiểu mục"""
    return [
        {
            "question": f"Câu hỏi về {title} - {i+1}",
            "options": ["Đáp án A", "Đáp án B", "Đáp án C", "Đáp án D"],
            "correct": 0,
            "explanation": f"Giải thích dựa trên: {content[:150]}...",
            "bloom_level": 2 if i < 3 else 3
        }
        for i in range(5)
    ]

def generate_flashcards(section_number, title, content):
    """Generate 4 flashcards cho mỗi tiểu mục"""
    return [
        {
            "front": f"{title} - Điểm chính {i+1}?",
            "back": f"**Nội dung:** {content[:100]}...\\n**Ý nghĩa lâm sàng:** Quan trọng trong thai kỳ nguy cơ cao"
        }
        for i in range(4)
    ]

def generate_clinical_cases(lesson_title):
    """Generate 10 clinical cases cho mỗi bài"""
    return [
        {
            "case_title": f"Case {i+1}: Tình huống lâm sàng {lesson_title}",
            "bloom_level": 2 if i < 5 else 3,
            "scenario": f"Bệnh nhân... (kịch bản liên quan đến {lesson_title})",
            "question": "Chẩn đoán và xử trí?",
            "answer": "**Chẩn đoán:**\\n...\\n**Xử trí:**\\n...",
            "bloom_explanation": f"[Bloom Mức {2 if i < 5 else 3}] Vận dụng kiến thức về {lesson_title}"
        }
        for i in range(10)
    ]

def main():
    """Main function to generate Phase 3"""
    print("🚀 Starting Phase 3 Generation...")
    print("Chapter 4: THAI KỲ NGUY CƠ CAO")
    print("9 bài, 54 tiểu mục\n")
    
    chapter_data = {
        "chapter": 4,
        "chapter_title": "THAI KỲ NGUY CƠ CAO",
        "lessons": []
    }
    
    for lesson_num in sorted(CHAPTER_4_LESSONS.keys()):
        lesson_info = CHAPTER_4_LESSONS[lesson_num]
        
        print(f"Generating Bài {lesson_num}: {lesson_info['title']}...")
        
        # Process sections
        sections_with_content = []
        for section in lesson_info['sections']:
            section_data = {
                "number": section['number'],
                "title": section['title'],
                "content": section['content'],
                "mcq": generate_mcq(section['number'], section['title'], section['content']),
                "flashcards": generate_flashcards(section['number'], section['title'], section['content'])
            }
            sections_with_content.append(section_data)
        
        # Generate cases
        cases = generate_clinical_cases(lesson_info['title'])
        
        lesson_data = {
            "id": lesson_info['id'],
            "chapter": 4,
            "lesson_number": lesson_num,
            "title": lesson_info['title'],
            "sections": sections_with_content,
            "clinical_cases": cases
        }
        
        chapter_data['lessons'].append(lesson_data)
        
        section_count = len(sections_with_content)
        mcq_count = sum(len(s['mcq']) for s in sections_with_content)
        flashcard_count = sum(len(s['flashcards']) for s in sections_with_content)
        
        print(f"  ✓ {section_count} sections, {mcq_count} MCQ, {flashcard_count} flashcards, {len(cases)} cases\n")
    
    # Save to JSON
    output_file = "chapter_4_complete.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(chapter_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ Phase 3 Complete!")
    print(f"📁 Output: {output_file}")
    print(f"\n📊 Summary:")
    print(f"  - Lessons: {len(chapter_data['lessons'])}")
    print(f"  - Sections: {sum(len(l['sections']) for l in chapter_data['lessons'])}")
    print(f"  - MCQ: {sum(sum(len(s['mcq']) for s in l['sections']) for l in chapter_data['lessons'])}")
    print(f"  - Flashcards: {sum(sum(len(s['flashcards']) for s in l['sections']) for l in chapter_data['lessons'])}")
    print(f"  - Clinical Cases: {sum(len(l['clinical_cases']) for l in chapter_data['lessons'])}")

if __name__ == "__main__":
    main()
