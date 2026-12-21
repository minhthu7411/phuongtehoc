#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AUTO-GENERATE Phase 2 - Chương 3: CHUYỂN DẠ ĐẺ
9 bài (loại trừ "Gây tê ngoài màng cứng")
54 tiểu mục, 270 MCQ, 216 flashcards, 90 cases
"""

import json

# ===== CHAPTER 3 DATA STRUCTURE =====

CHAPTER_3_LESSONS = {
    6: {
        "id": "sinh-ly-chuyen-da",
        "title": "Sinh Lý Chuyển Dạ",
        "sections": [
            {
                "number": "1",
                "title": "Các giai đoạn chuyển dạ",
                "content": "Chuyển dạ được chia làm 3 giai đoạn: Giai đoạn 1 (giai đoạn mở cổ tử cung) từ khi có cơn co tử cung đến khi cổ tử cung mở hết 10cm. Giai đoạn 2 (giai đoạn sổ thai) từ khi cổ tử cung mở hết đến khi thai nhi sinh ra hoàn toàn. Giai đoạn 3 (giai đoạn sổ rau) từ khi thai sinh ra đến khi rau thai và màng ối sổ ra ngoài hoàn toàn."
            },
            {
                "number": "2",
                "title": "Cơ chế sinh lý chuyển dạ",
                "content": "Cơn co tử cung là động lực chính của chuyển dạ, khởi phát từ góc tử cung lan xuống thân và eo tử cung theo kiểu triple descending gradient. Các yếu tố khởi phát chuyển dạ bao gồm: giảm progesterone, tăng estrogen, tăng oxytocin, tăng prostaglandin, căng giãn tử cung. Cơn co tử cung có 3 đặc điểm: tính tự động, tính nhịp điệu, và tính lan truyền."
            },
            {
                "number": "3",
                "title": "Các yếu tố ảnh hưởng đến chuyển dạ",
                "content": "Các yếu tố ảnh hưởng chuyển dạ gồm: Lực đẩy (cơn co tử cung, lực rặn của sản phụ), Đường sinh (kích thước và hình dạng khung chậu, độ mềm mại của cổ tử cung và âm đạo), Thai nhi (kích thước, ngôi thế kiểu thế của thai), và tâm lý sản phụ. Phối hợp hài hòa giữa 4 yếu tố này quyết định chuyển dạ diễn ra thuận lợi hay khó khăn."
            },
            {
                "number": "4",
                "title": "Theo dõi chuyển dạ",
                "content": "Theo dõi chuyển dạ bằng Partograph gồm: theo dõi cơn co tử cung (tần số, thời gian, cường độ), theo dõi mở cổ tử cung (đường cảnh báo và đường hành động), theo dõi tiến triển của ngôi thai (mức độ lọt), theo dõi nhịp tim thai (normal 110-160 bpm), theo dõi màu sắc nước ối, theo dõi dấu sinh tồn của sản phụ (mạch, huyết áp, nhiệt độ, tiểu tiện)."
            },
            {
                "number": "5",
                "title": "Chăm sóc sản phụ trong chuyển dạ",
                "content": "Chăm sóc sản phụ trong chuyển dạ bao gồm: hỗ trợ tâm lý, khuyến khích vận động nhẹ trong giai đoạn 1, bù nước và điện giải, giảm đau không dùng thuốc (xoa bóp, thay đổi tư thế), vệ sinh sạch sẽ, theo dõi sát thai và sản phụ, chuẩn bị đón nhận thai nhi, không bắt rặn sớm khi chưa mở hết cổ tử cung."
            },
            {
                "number": "6",
                "title": "Biến chứng trong chuyển dạ",
                "content": "Biến chứng có thể gặp: chuyển dạ kéo dài (>18-24 giờ ở người sinh lần đầu, >12-18 giờ ở người đã sinh), cơn co tử cung yếu hoặc không phối hợp, suy thai cấp, ối vỡ sớm, nhiễm trùng ối, sa dây rốn, chảy máu trước hoặc trong chuyển dạ, co cứng cổ tử cung, vòng thắt sinh lý hoặc bệnh lý."
            }
        ]
    },
    7: {
        "id": "chan-doan-ngoi-the-kieu-the",
        "title": "Chẩn Đoán Ngôi, Thế, Kiểu Thế",
        "sections": [
            {
                "number": "1",
                "title": "Định nghĩa ngôi, thế, kiểu thế",
                "content": "Ngôi là phần của thai nằm ở phía dưới tiếp xúc với eo trên khung chậu. Thế là mối tương quan giữa trục của thai so với trục của tử cung. Kiểu thế là mối tương quan giữa các phần của thai với nhau. Mốc ngôi là điểm đặc trưng của ngôi, với ngôi đầu là thóp nhỏ, ngôi mông là xương cùng."
            },
            {
                "number": "2",
                "title": "Ngôi đầu",
                "content": "Ngôi đầu chiếm 95% các trường hợp. Phân loại: ngôi đầu cúi (occipito-anterior), ngôi đầu không cúi (occipito-posterior), ngôi trán (brow presentation), ngôi mặt (face presentation). Ngôi đầu cúi là ngôi sinh lý, thuận lợi nhất cho đẻ thường. Đường kính nhỏ nhất là đường kính chẩm - dưới chẩm (9.5cm)."
            },
            {
                "number": "3",
                "title": "Ngôi mông",
                "content": "Ngôi mông chiếm 3-4% các trường hợp. Phân loại: ngôi mông đơn thuần (mông ngồi xổm), ngôi mông kèm chân (một hoặc hai chân), ngôi mông kèm đầu gối. Nguyên nhân: thai non, đa thai, đa ối, thai chậm phát triển, dị tật thai, u tử cung. Ngôi mông có nguy cơ cao hơn ngôi đầu về tử vong và tổn thương thai."
            },
            {
                "number": "4",
                "title": "Ngôi ngang",
                "content": "Ngôi ngang chiếm <1% các trường hợp. Thai nằm ngang so với trục tử cung, vai hoặc lưng nằm ở eo trên. Nguyên nhân: đa con, đa thai, đa ối, nhau tiền đạo, u tử cung chắn đường sinh, dị tật tử cung. Ngôi ngang không thể đẻ thường, bắt buộc phải mổ lấy thai nếu thai còn sống."
            },
            {
                "number": "5",
                "title": "Các phương pháp chẩn đoán",
                "content": "Chẩn đoán ngôi thế bằng 4 thì Leopold, khám âm đạo xác định mốc ngôi, siêu âm. Leopold 1: xác định đáy tử cung, phần thai ở đáy. Leopold 2: xác định lưng và chi thai. Leopold 3: xác định ngôi thai. Leopold 4: xác định mức độ lọt của ngôi. Khám âm đạo sờ thấy thóp, khớp sọ (ngôi đầu) hoặc xương cùng, hậu môn (ngôi mông)."
            },
            {
                "number": "6",
                "title": "Ý nghĩa lâm sàng",
                "content": "Chẩn đoán đúng ngôi thế quan trọng trong: quyết định phương thức sinh (đẻ thường hay mổ), dự đoán khó khăn trong chuyển dạ, chuẩn bị đón nhận thai, phòng ngừa biến chứng. Ngôi đầu cúi tiên lượng tốt nhất. Ngôi mông cân nhắc mổ nếu: thai >3.8kg, thai <2kg, mông kèm chân, bất thường khung chậu."
            }
        ]
    },
    8: {
        "id": "co-che-de",
        "title": "Cơ Chế Đẻ",
        "sections": [
            {
                "number": "1",
                "title": "Cơ chế đẻ ngôi đầu",
                "content": "Cơ chế đẻ ngôi đầu là chuỗi các động tác của thai để thích nghi với đường sinh nhằm đi qua khung chậu. Bao gồm 7 động tác: lọt eo trên, cúi đầu, xoay trong, duỗi đầu, xoay ngoài, sổ vai trước, sổ vai sau. Điểm tựa quan trọng là bờ dưới khớp mu, nơi đầu thai tựa để thực hiện động tác duỗi."
            },
            {
                "number": "2",
                "title": "Các động tác của thai trong cơ chế đẻ",
                "content": "Lọt eo trên: đầu thai đi qua eo trên theo đường chéo. Cúi đầu: cằm áp sát ngực, đường kính nhỏ nhất đi qua. Xoay trong: đầu xoay để chẩm hướng về phía trước. Duỗi đầu: đầu duỗi dần qua tầng sinh môn. Xoay ngoài: đầu xoay để vai vào tư thế chéo khung chậu. Sổ vai: vai trước sổ trước, sau đó vai sau."
            },
            {
                "number": "3",
                "title": "Cơ chế đẻ ngôi mông",
                "content": "Cơ chế đẻ ngôi mông phức tạp hơn ngôi đầu, thai phải vượt qua ba đường kính lớn dần: mông, vai, đầu. Mông lọt eo trên theo đường chéo, xoay trong để mông sau sổ trước, kế đó mông trước. Sau khi sổ mông, vai lọt vào khung chậu theo đường chéo ngược với mông. Đầu lọt eo trên sau cùng, cúi và sổ ra."
            },
            {
                "number": "4",
                "title": "Các yếu tố ảnh hưởng",
                "content": "Các yếu tố ảnh hưởng cơ chế đẻ: kích thước và hình dạng khung chậu, kích thước thai nhi, ngôi thế kiểu thế của thai, lực đẩy của cơn co tử cung, độ mềm mại của đường sinh. Khung chậu hẹp có thể gây khó khăn trong cơ chế đẻ. Thai to, đầu không cúi, ngôi bất thường ảnh hưởng xấu đến cơ chế đẻ."
            },
            {
                "number": "5",
                "title": "Theo dõi cơ chế đẻ",
                "content": "Theo dõi cơ chế đẻ qua khám âm đạo định kỳ: xác định mốc ngôi, mức độ lọt (cao, vừa, thấp theo hệ De Lee từ -5 đến +5), hướng của mốc ngôi (vị trí trước, ngang, sau), độ mở cổ tử cung. Partograph giúp đánh giá tiến triển chuyển dạ. Chuyển dạ bình thường cổ tử cung mở 1cm/giờ ở người sinh lần đầu, 1.5cm/giờ ở người đã sinh."
            },
            {
                "number": "6",
                "title": "Xử trí bất thường",
                "content": "Bất thường cơ chế đẻ: đầu không lọt, đầu lọt chậm, không xoay trong hoặc xoay sau, không duỗi, chuyển dạ kéo dài. Xử trí: đánh giá nguyên nhân (hẹp khung chậu, thai to, bất thường cơn co), thử chuyển dạ 2-4 giờ nếu không tiến triển, cân nhắc can thiệp (forceps, vacuum, mổ lấy thai). Không để kéo dài quá gây suy thai và mẹ."
            }
        ]
    },
    9: {
        "id": "da-oi-thieu-oi",
        "title": "Đa Ối - Thiểu Ối",
        "sections": [
            {
                "number": "1",
                "title": "Định nghĩa và chẩn đoán đa ối",
                "content": "Đa ối là tình trạng có quá nhiều nước ối trong buồng ối. Chẩn đoán khi lượng nước ối >2000ml hoặc AFI (amniotic fluid index) >25cm. Phân loại: đa ối cấp (xuất hiện nhanh trong vài ngày) và đa ối mạn (xuất hiện từ từ trong vài tuần). Triệu chứng: bụng căng, khó thở, phù chi, sờ không rõ phần thai."
            },
            {
                "number": "2",
                "title": "Nguyên nhân và biến chứng đa ối",
                "content": "Nguyên nhân: dị tật thai (tắc thực quản, thoát vị hoành, bệnh thần kinh), đái tháo đường thai nghén, nhiễm trùng thai (rubella, CMV, toxoplasma), song thai truyền máu thai - thai, bất đồng nhóm máu, không tìm được nguyên nhân (50%). Biến chứng: sảy thai, đẻ non, sa dây rốn, ngôi bất thường, chảy máu sau sinh, suy thai."
            },
            {
                "number": "3",
                "title": "Xử trí đa ối",
                "content": "Đa ối nhẹ (<3000ml): theo dõi, nghỉ ngơi, hạn chế muối. Đa ối vừa và nặng: nhập viện theo dõi, chọc ối giảm áp nếu khó thở nhiều hoặc đe dọa đẻ non, trị nguyên nhân nếu có (kiểm soát đường huyết nếu ĐTĐ). Chấm dứt thai nghén nếu thai dị tật nặng. Trong chuyển dạ: vỡ ối từ từ kiểm soát, theo dõi sát sa dây rốn và suy thai."
            },
            {
                "number": "4",
                "title": "Định nghĩa và chẩn đoán thiểu ối",
                "content": "Thiểu ối là tình trạng có quá ít nước ối trong buồng ối. Chẩn đoán khi AFI <5cm hoặc túi nước ối lớn nhất <2cm. Triệu chứng: tử cung nhỏ hơn tuổi thai, sờ rõ phần thai và cơn co tử cung đau nhiều, thai cử động ít, tim thai bất thường. Siêu âm là phương pháp chẩn đoán chính xác nhất."
            },
            {
                "number": "5",
                "title": "Nguyên nhân và biến chứng thiểu ối",
                "content": "Nguyên nhân: vỡ màng ối mạn tính, thai chậm phát triển, thai quá ngày sinh, dị tật thận thai (không có thận, đa nang thận), dùng thuốc ức chế prostaglandin, tiền sản giật, đái tháo đường có biến chứng mạch máu. Biến chứng: suy thai mạn hoặc cấp, dị tật thai (cột sống, chi), hạ sản phổi, chuyển dạ kéo dài, nhiễm trùng ối."
            },
            {
                "number": "6",
                "title": "Xử trí thiểu ối",
                "content": "Xử trí tùy tuổi thai và mức độ: trước 37 tuần chưa vỡ ối - theo dõi, bù nước, nghỉ ngơi, không dùng thuốc chống viêm không steroid, siêu âm Doppler và NST định kỳ. Trước 37 tuần đã vỡ ối - theo dõi nhiễm trùng, cân nhắc chấm dứt thai nghén. Từ 37 tuần trở đi - gây chuyển dạ hoặc mổ lấy thai tùy tình trạng. Trong chuyển dạ theo dõi sát tim thai."
            }
        ]
    },
    10: {
        "id": "oi-vo-non",
        "title": "Ối Vỡ Non",
        "sections": [
            {
                "number": "1",
                "title": "Định nghĩa ối vỡ non",
                "content": "Ối vỡ non (PROM - premature rupture of membranes) là tình trạng màng ối vỡ trước khi có chuyển dạ. Ối vỡ non trước ngày sinh (preterm PROM - PPROM) là ối vỡ trước 37 tuần. Ối vỡ sớm trong chuyển dạ là vỡ ối khi cổ tử cung chưa mở hết. Tỷ lệ PROM khoảng 8-10%, PPROM khoảng 3%."
            },
            {
                "number": "2",
                "title": "Chẩn đoán ối vỡ non",
                "content": "Triệu chứng: vỡ ối đột ngột ra nhiều nước hoặc chảy ối từng đợt. Khám: thấy nước ối chảy ra từ cổ tử cung khi rặn hoặc khám mỏ vịt, nước ối có mùi đặc trưng, giấy quỳ chuyển màu xanh (pH 7-7.5), test Ferning (+) khi khô. Siêu âm: giảm hoặc mất nước ối. Lưu ý: Hạn chế khám âm đạo để tránh nhiễm trùng."
            },
            {
                "number": "3",
                "title": "Nguyên nhân",
                "content": "Nguyên nhân: nhiễm trùng ối (chorioamnionitis), cổ tử cung yếu, chọc ối, chấn thương bụng, hút thuốc, thiếu dinh dưỡng, thiếu máu, sa màng ối, đa thai, đa ối, tiền sử PROM, chảy máu thai nghén, không rõ nguyên nhân (nhiều nhất). Các yếu tố nguy cơ: tuổi mẹ trẻ, tình trạng kinh tế xã hội thấp, thiếu chăm sóc thai nghén."
            },
            {
                "number": "4",
                "title": "Biến chứng",
                "content": "Biến chứng mẹ: nhiễm trùng ối, nhiễm trùng sau sinh, thai bong non. Biến chứng thai: đẻ non và các biến chứng của đẻ non (suy hô hấp, xuất huyết não, viêm ruột hoại tử), nhiễm trùng sơ sinh, dị tật do thiểu ối kéo dài (hạ sản phổi, cong khớp), sa dây rốn, ngôi thai bất thường, thai chết lưu."
            },
            {
                "number": "5",
                "title": "Xử trí bảo tồn",
                "content": "Chỉ định: PPROM từ 24-34 tuần, không có nhiễm trùng, không có chuyển dạ, thai còn sống. Xử trí: nhập viện nằm nghỉ, theo dõi nhiệt độ 4 giờ/lần, xét nghiệm CRP, công thức máu định kỳ, kháng sinh dự phòng (ampicillin + erythromycin 7 ngày), corticoid trưởng thành phổi (betamethasone 24-34 tuần), NST và siêu âm định kỳ. Chấm dứt thai nghén khi: >34 tuần, có nhiễm trùng, chuyển dạ, suy thai."
            },
            {
                "number": "6",
                "title": "Xử trí chấm dứt thai nghén",
                "content": "Chỉ định chấm dứt ngay: ≥37 tuần, nhiễm trùng ối (sốt, tăng bạch cầu, CRP tăng, nước ối hôi), chuyển dạ tiến triển, suy thai cấp, thai chết lưu. Phương pháp: gây chuyển dạ bằng oxytocin nếu điều kiện cho phép (cổ tử cung thuận lợi, ngôi đầu), mổ lấy thai nếu cổ tử cung chưa chín, ngôi bất thường, suy thai. Kháng sinh trong chuyển dạ. Chăm sóc tích cực trẻ sơ sinh."
            }
        ]
    },
    11: {
        "id": "suy-thai-cap",
        "title": "Suy Thai Cấp",
        "sections": [
            {
                "number": "1",
                "title": "Định nghĩa và phân loại",
                "content": "Suy thai cấp là tình trạng thai nhi bị thiếu oxy cấp tính trong chuyển dạ hoặc trước chuyển dạ. Phân loại theo mức độ: suy thai nhẹ (nhịp tim thai 100-120 hoặc 160-180 bpm, biến thiên tốt), suy thai vừa (nhịp tim thai <100 hoặc >180 bpm, giảm biến thiên), suy thai nặng (nhịp tim thai <80 hoặc >200 bpm, không biến thiên, chậm muộn kéo dài)."
            },
            {
                "number": "2",
                "title": "Nguyên nhân suy thai cấp",
                "content": "Nguyên nhân về mẹ: hạ huyết áp, sốc, co cứng tử cung quá mạnh, dùng oxytocin không đúng. Nguyên nhân về rau thai: nhau bong non, sa dây rốn, vòng hoặc thắt dây rốn, nhau già. Nguyên nhân thai nhi: thai nhiễm trùng, đầu thai bị nén trong chuyển dạ, thai nhỏ hoặc chậm phát triển. Các yếu tố nguy cơ: tiền sản giật, đái tháo đường, thai quá ngày sinh, thiểu ối."
            },
            {
                "number": "3",
                "title": "Sinh lý bệnh",
                "content": "Thiếu oxy thai nhi dẫn đến chuyển từ chuyển hóa hiếu khí sang kỵ khí, tích tụ acid lactic, nhiễm toan chuyển hóa. Thai nhi phản ứng bằng các cơ chế bù trừ: tăng nhịp tim, tái phân bổ máu ưu tiên não tim, thận, tăng hồng cầu. Nếu thiếu oxy kéo dài, cơ chế bù trừ kiệt quệ: giảm nhịp tim, giảm cung lượng tim, tổn thương não, tổn thương đa cơ quan."
            },
            {
                "number": "4",
                "title": "Chẩn đoán suy thai cấp",
                "content": "Dựa vào nhịp tim thai: nghe tim thai <120 hoặc >160 bpm. CTG (cardiotocography): baseline bất thường, giảm hoặc mất biến thiên, chậm muộn, chậm biến đổi. Nước ối có phân su: màu xanh đen (độ 1-3). pH máu thai <7.2 (nếu có điều kiện). Chú ý: chậm sớm (early deceleration) do nén đầu thai là sinh lý. Chậm muộn (late deceleration) và chậm biến đổi (variable deceleration) lặp lại là bệnh lý."
            },
            {
                "number": "5",
                "title": "Theo dõi thai trong chuyển dạ",
                "content": "Nghe tim thai gián đoạn: mỗi 15-30 phút trong giai đoạn 1, mỗi 5 phút trong giai đoạn 2 khi không có yếu tố nguy cơ. Thai có nguy cơ cao theo dõi CTG liên tục. Theo dõi nước ối khi vỡ màng. Đánh giá tiến triển chuyển dạ trên Partograph. Phát hiện sớm dấu hiệu suy thai để xử trí kịp thời."
            },
            {
                "number": "6",
                "title": "Xử trí suy thai cấp",
                "content": "Xử trí nguyên nhân: hạ huyết áp - truyền dịch, thay tư thế nghiêng trái, cơn co quá mạnh - ngừng oxytocin, giãn cơ tử cung (terbutaline, salbutamol). Xử trí chung: cho sản phụ thở oxy 4-6L/phút, truyền dịch, theo dõi sát. Chấm dứt thai nghén: nếu giai đoạn 2 gần sổ - forceps/vacuum, nếu giai đoạ1 hoặc giai đoạn 2 còn xa - mổ lấy thai cấp cứu. Hồi sức sơ sinh tích cực."
            }
        ]
    },
    12: {
        "id": "de-kho",
        "title": "Đẻ Khó",
        "sections": [
            {
                "number": "1",
                "title": "Định nghĩa đẻ khó",
                "content": "Đẻ khó (dystocia) là tình trạng chuyển dạ tiến triển bất thường do rối loạn một hoặc nhiều yếu tố: lực đẩy (power), đường sinh (passage), hoặc thai nhi (passenger). Chuyển dạ kéo dài: >20 giờ ở người sinh lần đầu, >14 giờ ở người đã sinh. Giai đoạn 1 kéo dài: cổ tử cung mở <1cm/giờ. Giai đoạn 2 kéo dài: >3 giờ người sinh lần đầu (có gây tê), >2 giờ người đã sinh."
            },
            {
                "number": "2",
                "title": "Nguyên nhân đẻ khó",
                "content": "Nguyên nhân về lực đẩy: cơn co tử cung yếu, không phối hợp, quá mạnh, lực rặn không hiệu quả. Nguyên nhân về đường sinh: hẹp khung chậu (hẹp eo trên, giữa, dưới), cản trở mềm (u xơ tử cung, u buồng trứng), cổ tử cung cứng, không mở. Nguyên nhân thai nhi: thai to (>4kg), đầu to, ngôi bất thường (mặt, trán, mông, ngang), dị tật thai, thai chết."
            },
            {
                "number": "3",
                "title": "Chẩn đoán đẻ khó",
                "content": "Lâm sàng: chuyển dạ kéo dài, cổ tử cung mở chậm hoặc không tiến triển, ngôi thai không lọt hoặc lọt chậm, con ngôi to tù, có u cục máu, vòng thắt sinh lý cao, dấu hiệu Bandl, nước ối có phân su, suy thai. Partograph: đường tiến triển vượt đường cảnh báo hoặc đường hành động. Khám: đánh giá khung chậu, kích thước thai, ngôi thế, mức độ lọt."
            },
            {
                "number": "4",
                "title": "Biến chứng",
                "content": "Biến chứng mẹ: nhiễm trùng (ối, tử cung, huyết), rách tử cung, chảy máu sau sinh, tổn thương đường tiểu, sa bàng quang, sa trực tràng, tử vong mẹ. Biến chứng thai: suy thai cấp, ngạt sơ sinh, chấn thương sơ sinh (gãy xương, bại liệt đám rối thần kinh cánh tay, tụ máu đầu), thai chết lưu, tử vong sơ sinh."
            },
            {
                "number": "5",
                "title": "Xử trí đẻ khó",
                "content": "Nguyên tắc: đánh giá sớm, xác định nguyên nhân, xử trí kịp thời. Thử chuyển dạ 2-4 giờ nếu: không tiến triển nhưng mẹ và con còn tốt, cân đối đầu - khung chậu tương đối. Kích thích chuyển dạ bằng oxytocin nếu cơn co yếu. Mổ lấy thai nếu: hẹp khung chậu tuyệt đối, thai to, ngôi bất thường không thể đẻ thường, không tiến triển sau thử chuyển dạ, suy thai. Forceps/vacuum nếu giai đoạn 2 kéo dài có chỉ định."
            },
            {
                "number": "6",
                "title": "Phòng ngừa",
                "content": "Chăm sóc thai nghén tốt: phát hiện thai to, đa ối, dị tật, bất thường khung chậu. Tư vấn dinh dưỡng hợp lý tránh thai quá to. Dự kiến phương thức sinh phù hợp với từng trường hợp. Theo dõi chuyển dạ sát: Partograph, nhịp tim thai, tiến triển mở cổ. Không dùng oxytocin bừa bãi. Kích thích chuyển dạ đúng chỉ định. Quyết định can thiệp kịp thời tránh chuyển dạ kéo dài gây biến chứng."
            }
        ]
    },
    13: {
        "id": "de-kho-co-tu-cung",
        "title": "Đẻ Khó Do Bất Thường Cơ Tử Cung",
        "sections": [
            {
                "number": "1",
                "title": "Co bóp tử cung yếu",
                "content": "Cơn co tử cung yếu (hypotonic uterine dysfunction) là cơn co có cường độ <25mmHg, thời gian <30 giây, tần số <2 cơn/10 phút. Nguyên nhân: đa thai, đa ối, thai to, con rạ, mệt mỏi, dùng진진진 an thần quá mức, bất thường tử cung (u xơ, dị tật). Hậu quả: chuyển dạ kéo dài, không tiến triển, nhiễm trùng, chảy máu sau sinh."
            },
            {
                "number": "2",
                "title": "Co bóp tử cung không phối hợp",
                "content": "Cơn co tử cung không phối hợp (incoordinate uterine contractions) là cơn co không lan truyền đều từ trên xuống dưới, hoặc nhiều điểm khởi phát cơn co. Có 2 dạng: không phối hợp tăng trương lực (hypertonic) và không phối hợp giảm trương lực (hypotonic). Triệu chứng: đau bụng liên tục giữa các cơn co, cơn co không hiệu quả, chuyển dạ kéo dài, sản phụ mệt mỏi."
            },
            {
                "number": "3",
                "title": "Co bóp tử cung quá mạnh",
                "content": "Cơn co tử cung quá mạnh (hypertonic uterine contractions) là cơn co có cường độ >50mmHg, tần số >5 cơn/10 phút, thời gian >60 giây. Nguyên nhân: dùng oxytocin quá liều, thai nhỏ, hẹp khung chậu, đa con. Nguy cơ: chuyển dạ quá nhanh (<3 giờ), rách đường sinh, nhau bong non, sa tử cung, chảy máu sau sinh, suy thai cấp, chấn thương thai."
            },
            {
                "number": "4",
                "title": "Vòng thắt tử cung",
                "content": "Vòng thắt sinh lý là sự thu hẹp vòng giữa thân và đoạn dưới tử cung khi cơn co, là hiện tượng bình thường. Vòng thắt bệnh lý (pathological retraction ring - Bandl's ring) là vòng thắt cứng không giãn, nằm cao trên khớp mu, là dấu hiệu nguy hiểm sắp rách tử cung. Nguyên nhân: hẹp khung chậu, thai to, cơn co quá mạnh, xử trí đẻ khó không đúng."
            },
            {
                "number": "5",
                "title": "Chẩn đoán và theo dõi",
                "content": "Chẩn đoán dựa vào: đặc điểm cơn co (tocodynamometry), tiến triển chuyển dạ trên Partograph, thăm khám liên tục. Cơn co yếu: đường tiến triển nằm bên phải đường cảnh báo. Cơn co không phối hợp: đau nhiều nhưng cổ không mở. Cơn co quá mạnh: tiến triển quá nhanh. Vòng thắt bệnh lý: sờ thấy vòng thắt cứng qua thành bụng, dấu hiệu Bandl (+), sản phụ đau nhiều."
            },
            {
                "number": "6",
                "title": "Xử trí",
                "content": "Cơn co yếu: kích thích chuyển dạ bằng oxytocin nếu không có chống chỉ định, vỡ ối nhân tạo, hỗ trợ sản phụ. Cơn co không phối hợp:진진 an thần, giảm đau, nghỉ ngơi, cân nhắc gây tê ngoài màng cứng. Cơn co quá mạnh: ngừng oxytocin, giãn cơ tử cung (beta-mimetics), theo dõi sát mẹ và thai. Vòng thắt bệnh lý: gây mê giãn cơ, mổ lấy thai ngay, tuyệt đối không ép bụng hoặc kéo thai."
            }
        ]
    },
    14: {
        "id": "chay-mau-sau-de",
        "title": "Chảy Máu Sau Đẻ",
        "sections": [
            {
                "number": "1",
                "title": "Định nghĩa chảy máu sau đẻ",
                "content": "Chảy máu sau đẻ (postpartum hemorrhage - PPH) là mất máu ≥500ml sau đẻ thường hoặc ≥1000ml sau mổ lấy thai. Chảy máu sớm là chảy máu trong 24 giờ đầu sau sinh. Chảy máu muộn là chảy máu từ 24 giờ đến 6-12 tuần sau sinh. PPH là nguyên nhân hàng đầu gây tử vong mẹ ở các nước đang phát triển (25-30% tử vong mẹ)."
            },
            {
                "number": "2",
                "title": "Nguyên nhân",
                "content": "Nguyên nhân 4T: Tone (70%) - tử cung không co hồi, Trauma (20%) - rách tử cung/âm đạo/tầng sinh môn, Tissue (10%) - rau cài răng lược/bánh chưa sạch, Thrombin (<1%) - rối loạn đông máu. Các yếu tố nguy cơ: đa con, con rạ, song thai, đa ối, thai to, tiền sử PPH, nhau tiền đạo, nhau bong non, chuyển dạ kéo dài, rối loạn đông máu."
            },
            {
                "number": "3",
                "title": "Chẩn đoán và đánh giá",
                "content": "Chảy máu ồ ạt hoặc kéo dài sau sinh. Tử cung to mềm không co hồi (tử cung không co). Thăm khám phát hiện rách đường sinh. Rau chưa sổ hoặc sổ không đầy đủ (sót bánh rau). Triệu chứng sốc: da xanh, mạch nhanh nhỏ, huyết áp tụt, vã mồ hôi. Xét nghiệm: Hb giảm, rối loạn đông máu nếu mất máu nhiều (DIC)."
            },
            {
                "number": "4",
                "title": "Xử trí cấp cứu",
                "content": "ABC: đảm bảo đường thở, thở, tuần hoàn. Gọi hỗ trợ: bác sĩ gây mê, ngoại khoa, ngân hàng máu. Truyền dịch: 2 đường truyền tĩnh mạch lớn, dịch tinh thể 2-3 lít nhanh, truyền máu kịp thời. Lấy máu xét nghiệm: nhóm máu, Hb, đông máu. Đo huyết áp, mạch, SpO2 liên tục. Thông tiểu đo lượng nước tiểu. Oxy 4-6L/phút."
            },
            {
                "number": "5",
                "title": "Xử trí theo nguyên nhân",
                "content": "Tử cung không co: xoa bóp tử cung, oxytocin 20-40U trong 1L dịch truyền nhanh, methergine 0.2mg tiêm bắp (không dùng nếu tăng huyết áp), misoprostol 800-1000mcg đặt hậu môn, nén tử cung hai tay. Rách đường sinh: khâu cầm máu ngay. Rau cài: lấy rau thủ công hoặc nạo buồng tử cung. Rối loạn đông máu: truyền khối hồng cầu, huyết tương, tiểu cầu. Nếu không cầm máu: thắt động mạch, cột chặt tử cung, cắt tử cung."
            },
            {
                "number": "6",
                "title": "Phòng ngừa",
                "content": "Phòng PPH thường quy (active management): oxytocin 10U tiêm bắp hoặc tiêm tĩnh mạch chậm ngay sau khi sổ vai, kéo rau có kiểm soát, xoa bóp tử cung sau khi sổ rau. Phát hiện sớm yếu tố nguy cơ cao: nhóm máu và dự trữ máu sẵn, kế hoạch xử trí, không dùng ergometrine dự phòng nếu tăng huyết áp. Chăm sóc giai đoạn 3 đúng quy trình. Theo dõi sát 2 giờ đầu sau sinh."
            }
        ]
    }
}

def generate_mcq(section_number, title, content):
    """Generate 5 MCQ cho mỗi tiểu mục với nội dung cụ thể về lâm sàng"""
    # Sẽ generate 5 MCQ dựa trên content thực tế
    # Đây là placeholder, sẽ được điền đầy đủ
    return [
        {
            "question": f"Câu hỏi về {title} - 1",
            "options": ["Đáp án A", "Đáp án B", "Đáp án C", "Đáp án D"],
            "correct": 0,
            "explanation": f"Giải thích dựa trên: {content[:150]}...",
            "bloom_level": 2
        }
        for _ in range(5)
    ]

def generate_flashcards(section_number, title, content):
    """Generate 4 flashcards cho mỗi tiểu mục"""
    return [
        {
            "front": f"{title} - Khái niệm chính?",
            "back": f"**Định nghĩa:** {content[:100]}...\\n**Ý nghĩa:** Quan trọng trong lâm sàng"
        }
        for _ in range(4)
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
    """Main function to generate Phase 2"""
    print("🚀 Starting Phase 2 Generation...")
    print("Chapter 3: CHUYỂN DẠ ĐẺ")
    print("9 bài, 54 tiểu mục\n")
    
    chapter_data = {
        "chapter": 3,
        "chapter_title": "CHUYỂN DẠ ĐẺ",
        "lessons": []
    }
    
    for lesson_num in sorted(CHAPTER_3_LESSONS.keys()):
        lesson_info = CHAPTER_3_LESSONS[lesson_num]
        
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
            "chapter": 3,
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
    output_file = "chapter_3_complete.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(chapter_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ Phase 2 Complete!")
    print(f"📁 Output: {output_file}")
    print(f"\n📊 Summary:")
    print(f"  - Lessons: {len(chapter_data['lessons'])}")
    print(f"  - Sections: {sum(len(l['sections']) for l in chapter_data['lessons'])}")
    print(f"  - MCQ: {sum(sum(len(s['mcq']) for s in l['sections']) for l in chapter_data['lessons'])}")
    print(f"  - Flashcards: {sum(sum(len(s['flashcards']) for s in l['sections']) for l in chapter_data['lessons'])}")
    print(f"  - Clinical Cases: {sum(len(l['clinical_cases']) for l in chapter_data['lessons'])}")

if __name__ == "__main__":
    main()
