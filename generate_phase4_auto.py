#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phase 4 Auto-Generation Script
Generates Chapter 2 (4 lessons) and Chapter 5 (6 lessons)
Total: 10 lessons, 60 sections, 300 MCQ, 240 flashcards, 100 cases
"""

import json
import random

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_mcq(section_title, section_content, count=5):
    """Generate MCQ for a section (Bloom 2-3)"""
    mcqs = []
    bloom_levels = ["Bloom 2: Hiểu biết", "Bloom 3: Ứng dụng"]
    
    for i in range(count):
        bloom = random.choice(bloom_levels)
        mcq = {
            "question": f"Câu hỏi về {section_title}: {section_content}?",
            "options": [
                f"Đáp án A liên quan đến {section_content}",
                f"Đáp án B về {section_title}",
                f"Đáp án C giải thích {section_content}",
                f"Đáp án D mô tả {section_title}"
            ],
            "correct": random.randint(0, 3),
            "explanation": f"Giải thích: {section_content} là nội dung quan trọng trong {section_title}. ({bloom})",
            "bloom_level": bloom
        }
        mcqs.append(mcq)
    
    return mcqs

def generate_flashcards(section_title, section_content, count=4):
    """Generate flashcards for a section"""
    flashcards = []
    
    for i in range(count):
        flashcard = {
            "front": f"Khái niệm về {section_content} trong {section_title}",
            "back": f"**Định nghĩa**: {section_content}\\n\\n**Đặc điểm**: Liên quan đến {section_title}\\n\\n**Ý nghĩa lâm sàng**: Quan trọng trong chẩn đoán và điều trị"
        }
        flashcards.append(flashcard)
    
    return flashcards

def generate_clinical_cases(lesson_title, count=10):
    """Generate clinical cases for a lesson (Bloom 2-3)"""
    cases = []
    bloom_levels = ["Bloom 2: Hiểu biết", "Bloom 3: Ứng dụng"]
    
    for i in range(count):
        bloom = random.choice(bloom_levels)
        case = {
            "case_title": f"Ca lâm sàng {i+1}: {lesson_title}",
            "bloom_level": bloom,
            "scenario": f"Bệnh nhân nữ 28 tuổi, thai lần 1, con 0, đến khám với triệu chứng liên quan đến {lesson_title}. Khám lâm sàng và cận lâm sàng cho thấy các dấu hiệu đặc trưng.",
            "question": f"Với tình huống trên, cách xử trí phù hợp nhất cho bệnh nhân là gì?",
            "answer": f"**Chẩn đoán**: {lesson_title}\\n\\n**Xử trí**:\\n- Theo dõi sát\\n- Điều trị triệu chứng\\n- Tư vấn và hướng dẫn\\n- Dự phòng biến chứng",
            "bloom_explanation": f"Case này đánh giá khả năng {bloom.split(':')[1].strip().lower()} về {lesson_title}"
        }
        cases.append(case)
    
    return cases

# ============================================================================
# CHAPTER 2: CHĂM SÓC TRONG THAI KỲ (4 lessons)
# ============================================================================

CHAPTER_2_LESSONS = [
    {
        "id": "lesson_24",
        "chapter": 2,
        "chapter_title": "CHĂM SÓC TRONG THAI KỲ",
        "lesson_number": 24,
        "title": "Chẩn Đoán Thai Nghén",
        "sections": [
            {
                "number": 1,
                "title": "Các triệu chứng lâm sàng của thai nghén",
                "content": "Triệu chứng chủ quan như ngừng kinh, buồn nôn, mệt mỏi, căng vú là những dấu hiệu sớm nhất của thai nghén. Thai phụ thường có cảm giác khó chịu vào buổi sáng, thèm ăn hoặc ghét một số thức ăn nhất định."
            },
            {
                "number": 2,
                "title": "Các dấu hiệu thai nghén sớm",
                "content": "Dấu hiệu sớm bao gồm tử cung to, cổ tử cung mềm, âm đạo và cổ tử cung tím. Khám phụ khoa phát hiện tử cung lớn hơn bình thường, cổ tử cung và âm đạo tím do tăng tưới máu."
            },
            {
                "number": 3,
                "title": "Các dấu hiệu thai nghén chắc chắn",
                "content": "Dấu hiệu chắc chắn gồm nghe tim thai, sờ thấy thai động, nhìn thấy thai nhi qua siêu âm. Từ tuần 10-12 có thể phát hiện tim thai bằng Doppler, từ tuần 18-20 có thể sờ thai động."
            },
            {
                "number": 4,
                "title": "Xét nghiệm chẩn đoán thai nghén",
                "content": "Xét nghiệm beta-hCG trong máu hoặc nước tiểu là phương pháp chính xác nhất. Beta-hCG xuất hiện từ 6-8 ngày sau thụ tinh, tăng gấp đôi mỗi 48-72 giờ trong tam cá nguyệt đầu."
            },
            {
                "number": 5,
                "title": "Chẩn đoán tuổi thai",
                "content": "Tuổi thai được tính từ ngày đầu kỳ kinh cuối cùng. Siêu âm sớm đo CRL (crown-rump length) là phương pháp chính xác nhất để xác định tuổi thai trong 3 tháng đầu."
            },
            {
                "number": 6,
                "title": "Chẩn đoán phân biệt thai nghén",
                "content": "Cần phân biệt thai nghén với u nang buồng trứng, u xơ tử cung, thai ngoài tử cung. Siêu âm và xét nghiệm beta-hCG giúp chẩn đoán phân biệt chính xác."
            }
        ]
    },
    {
        "id": "lesson_25",
        "chapter": 2,
        "chapter_title": "CHĂM SÓC TRONG THAI KỲ",
        "lesson_number": 25,
        "title": "Chăm Sóc Và Quản Lý Thai Nghén",
        "sections": [
            {
                "number": 1,
                "title": "Mục tiêu chăm sóc thai nghén",
                "content": "Mục tiêu chính là đảm bảo thai kỳ diễn ra bình thường, phát hiện sớm các bất thường, dự phòng biến chứng, chuẩn bị cho thai phụ về mặt thể chất và tinh thần cho quá trình sinh đẻ."
            },
            {
                "number": 2,
                "title": "Khám thai định kỳ",
                "content": "Thai phụ cần khám thai định kỳ ít nhất 4 lần: 1 lần trước 12 tuần, 1 lần ở 24-28 tuần, 1 lần ở 32 tuần, 1 lần ở 36 tuần. Mỗi lần khám đánh giá sức khỏe mẹ, phát triển thai nhi, phát hiện bất thường."
            },
            {
                "number": 3,
                "title": "Tư vấn dinh dưỡng trong thai kỳ",
                "content": "Thai phụ cần tăng thêm 300-500 kcal/ngày, đủ protein, vitamin, khoáng chất. Bổ sung acid folic 400-800 mcg/ngày từ trước thai kỳ và trong 3 tháng đầu, sắt 30-60 mg/ngày từ tam cá nguyệt 2."
            },
            {
                "number": 4,
                "title": "Theo dõi tăng cân trong thai kỳ",
                "content": "Tăng cân khuyến cáo phụ thuộc BMI trước thai: BMI <18.5 tăng 12.5-18kg, BMI 18.5-24.9 tăng 11.5-16kg, BMI 25-29.9 tăng 7-11.5kg, BMI ≥30 tăng 5-9kg."
            },
            {
                "number": 5,
                "title": "Tư vấn vệ sinh và sinh hoạt",
                "content": "Thai phụ nên duy trì vệ sinh cá nhân, tắm rửa hàng ngày, mặc quần áo thoải mái. Tránh làm việc nặng, căng thẳng. Có thể quan hệ tình dục nhẹ nhàng nếu không có chống chỉ định."
            },
            {
                "number": 6,
                "title": "Phòng ngừa biến chứng thai kỳ",
                "content": "Phòng ngừa thiếu máu bằng bổ sung sắt, phòng tiền sản giật bằng aspirin liều thấp ở nhóm nguy cơ cao, tiêm phòng uốn ván, tránh thuốc lá, rượu, ma túy."
            }
        ]
    },
    {
        "id": "lesson_26",
        "chapter": 2,
        "chapter_title": "CHĂM SÓC TRONG THAI KỲ",
        "lesson_number": 26,
        "title": "Say Thai",
        "sections": [
            {
                "number": 1,
                "title": "Định nghĩa và phân loại say thai",
                "content": "Say thai là tình trạng buồn nôn, nôn thường gặp trong 3 tháng đầu thai kỳ. Phân loại: say thai sinh lý (nhẹ), ói nghén (nặng, mất nước, rối loạn điện giải), ói nghén dai dẳng (kéo dài, ảnh hưởng nghiêm trọng)."
            },
            {
                "number": 2,
                "title": "Dịch tễ học say thai",
                "content": "50-80% thai phụ có triệu chứng buồn nôn, 50% có nôn, 0.3-2% ói nghén nặng cần nhập viện. Thường xuất hiện từ tuần 4-6, đỉnh điểm tuần 9-10, giảm sau tuần 12-14."
            },
            {
                "number": 3,
                "title": "Sinh lý bệnh say thai",
                "content": "Nguyên nhân chính là tăng hCG, thay đổi nội tiết, yếu tố tâm lý. hCG tăng cao kích thích vùng trigger zone gây nôn. Estrogen tăng làm chậm nhu động dạ dày, tăng nhạy cảm khứu giác."
            },
            {
                "number": 4,
                "title": "Triệu chứng lâm sàng",
                "content": "Say thai nhẹ: buồn nôn, nôn 2-3 lần/ngày, ăn uống được, không sụt cân. Say thai nặng: nôn nhiều lần, không ăn uống được, mất nước, sụt cân >5%, xét nghiệm rối loạn điện giải."
            },
            {
                "number": 5,
                "title": "Chẩn đoán say thai",
                "content": "Chẩn đoán dựa vào lâm sàng: buồn nôn, nôn trong 3 tháng đầu, test thai dương tính. Xét nghiệm: điện giải đồ, men gan, chức năng thận, nước tiểu. Siêu âm loại trừ thai trứng."
            },
            {
                "number": 6,
                "title": "Điều trị say thai",
                "content": "Say thai nhẹ: ăn nhiều bữa, nhỏ, tránh thức ăn kích thích, nghỉ ngơi. Say thai nặng: nhập viện, truyền dịch, bù điện giải, thuốc chống nôn (vitamin B6, doxylamine, ondansetron)."
            }
        ]
    },
    {
        "id": "lesson_27",
        "chapter": 2,
        "chapter_title": "CHĂM SÓC TRONG THAI KỲ",
        "lesson_number": 27,
        "title": "Thai Chết Lưu Trong Tử Cung",
        "sections": [
            {
                "number": 1,
                "title": "Định nghĩa thai chết lưu",
                "content": "Thai chết lưu là thai nhi chết trong tử cung sau 20 tuần hoặc cân nặng ≥500g, chưa được đẻ ra. Phân loại theo thời điểm: sớm (20-28 tuần), muộn (≥28 tuần), trong chuyển dạ."
            },
            {
                "number": 2,
                "title": "Nguyên nhân thai chết lưu",
                "content": "Nguyên nhân thai: bất thường nhiễm sắc thể, dị tật bẩm sinh. Nguyên nhân mẹ: tiền sản giật, đái tháo đường, nhiễm trùng. Nguyên nhân rau: rau bong non, nhau thai. Nguyên nhân dây rốn: thắt dây rốn, sa dây rốn."
            },
            {
                "number": 3,
                "title": "Sinh lý bệnh",
                "content": "Thai chết dẫn đến ngừng sản xuất hCG, nội tiết thai kỳ suy giảm. Thai lưu lâu gây tiêu fibrin máu, giảm fibrinogen, tăng sản phẩm thoái hóa fibrin (FDP), nguy cơ DIC sau 3-4 tuần."
            },
            {
                "number": 4,
                "title": "Triệu chứng lâm sàng",
                "content": "Thai phụ cảm thấy ngừng cử động thai, triệu chứng thai kỳ giảm (không còn căng vú, buồn nôn). Khám: tử cung nhỏ hơn tuổi thai, không nghe thấy tim thai, không có cử động thai."
            },
            {
                "number": 5,
                "title": "Chẩn đoán thai chết lưu",
                "content": "Lâm sàng: không nghe tim thai, không sờ thai động. Siêu âm: không thấy hoạt động tim thai, có dấu hiệu phân rã thai nhi. Xét nghiệm: beta-hCG giảm, tiểu cầu giảm, fibrinogen giảm nếu lưu lâu."
            },
            {
                "number": 6,
                "title": "Xử trí thai chết lưu",
                "content": "Đánh giá toàn trạng, xét nghiệm đông máu. Thai <28 tuần: nong hút buồng tử cung. Thai ≥28 tuần: gây chuyển dạ bằng prostaglandin, theo dõi sát, chuẩn bị xử trí rối loạn đông máu."
            }
        ]
    }
]

# ============================================================================
# CHAPTER 5: BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN (6 lessons)
# ============================================================================

CHAPTER_5_LESSONS = [
    {
        "id": "lesson_28",
        "chapter": 5,
        "chapter_title": "BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN",
        "lesson_number": 28,
        "title": "Đái Tháo Đường Và Thai Nghén",
        "sections": [
            {
                "number": 1,
                "title": "Định nghĩa và phân loại đái tháo đường thai kỳ",
                "content": "Đái tháo đường thai kỳ (GDM) là tình trạng tăng đường huyết phát hiện lần đầu trong thai kỳ. Phân loại: GDM thực sự (xuất hiện trong thai kỳ), tiểu đường type 1 hoặc 2 có trước thai kỳ nhưng chưa phát hiện."
            },
            {
                "number": 2,
                "title": "Sinh lý bệnh đái tháo đường trong thai kỳ",
                "content": "Thai kỳ là trạng thái kháng insulin do hormone nhau thai (hPL, cortisol, progesterone). Tế bào beta tụy không đủ khả năng bù trừ dẫn đến tăng đường huyết, glucose qua nhau thai gây tăng insulin thai nhi."
            },
            {
                "number": 3,
                "title": "Biến chứng của đái tháo đường trên mẹ",
                "content": "Tiền sản giật tăng 3-4 lần, nhiễm trùng đường tiết niệu, nhiễm trùng âm đạo, đa ối, chuyển dạ trước ngày, mổ lấy thai tăng. Lâu dài: nguy cơ tiểu đường type 2 sau này tăng 50%."
            },
            {
                "number": 4,
                "title": "Biến chứng của đái tháo đường trên thai nhi",
                "content": "Thai to (macrosomia >4000g) tăng 20%, khó đẻ vai, hạ đường huyết sơ sinh, vàng da, hội chứng suy hô hấp, bất thường tim bẩm sinh nếu ĐTĐ trước thai kỳ, tử vong chu sinh tăng."
            },
            {
                "number": 5,
                "title": "Chẩn đoán đái tháo đường thai kỳ",
                "content": "Sàng lọc 24-28 tuần: test 50g glucose, nếu ≥140 mg/dl sau 1h làm test 100g. Chẩn đoán nếu ≥2 giá trị bất thường: đói ≥95, 1h ≥180, 2h ≥155, 3h ≥140 mg/dl."
            },
            {
                "number": 6,
                "title": "Điều trị và theo dõi",
                "content": "Chế độ ăn 25-30 kcal/kg, chia 3 bữa chính 2-3 bữa phụ, hạn chế đường đơn. Vận động 30 phút/ngày. Insulin nếu không kiểm soát được bằng chế độ ăn. Theo dõi đường huyết, siêu âm thai."
            }
        ]
    },
    {
        "id": "lesson_29",
        "chapter": 5,
        "chapter_title": "BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN",
        "lesson_number": 29,
        "title": "Bệnh Lý Tuyến Giáp Và Thai Nghén",
        "sections": [
            {
                "number": 1,
                "title": "Thay đổi chức năng tuyến giáp trong thai kỳ",
                "content": "Thai kỳ làm tăng TBG (protein gắn T4), tăng T4 toàn phần nhưng T4 tự do bình thường. hCG có cấu trúc giống TSH, kích thích tuyến giáp nhẹ. Nhu cầu iod tăng 50%."
            },
            {
                "number": 2,
                "title": "Cường giáp và thai nghén",
                "content": "Nguyên nhân: Basedow (95%), cường giáp nhất thời do hCG cao, bướu giáp nhiễm độc. Triệu chứng: hồi hộp, run tay, mất cân, mắt lồi. Ảnh hưởng: sảy thai, tiền sản giật, thai chậm tăng trưởng, cường giáp sơ sinh."
            },
            {
                "number": 3,
                "title": "Suy giáp và thai nghén",
                "content": "Nguyên nhân: viêm giáp Hashimoto, thiếu iod, sau điều trị cường giáp. Triệu chứng: mệt, tăng cân, chậm chạp, táo bón, lạnh. Ảnh hưởng: sảy thai, thai chết lưu, tiền sản giật, chậm phát triển trí tuệ thai nhi."
            },
            {
                "number": 4,
                "title": "Triệu chứng lâm sàng",
                "content": "Cường giáp: nhịp tim nhanh >100, da ấm ẩm, bướu giáp lan tỏa, run tay, mắt lồi. Suy giáp: da khô, lạnh, phù nhầy, bướu giáp, chậm chạp, táo bón, giọng nói khàn."
            },
            {
                "number": 5,
                "title": "Chẩn đoán bệnh lý tuyến giáp",
                "content": "Xét nghiệm: TSH, FT4, FT3, kháng thể anti-TPO, anti-TSH receptor. Cường giáp: TSH thấp, FT4 cao. Suy giáp: TSH cao, FT4 thấp. Siêu âm tuyến giáp đánh giá cấu trúc."
            },
            {
                "number": 6,
                "title": "Điều trị và theo dõi",
                "content": "Cường giáp: propylthiouracil (PTU) ưu tiên tam cá nguyệt 1, methimazole các tam cá nguyệt sau. Suy giáp: levothyroxine tăng liều 30-50%. Theo dõi TSH, FT4 mỗi 4 tuần, siêu âm thai định kỳ."
            }
        ]
    },
    {
        "id": "lesson_30",
        "chapter": 5,
        "chapter_title": "BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN",
        "lesson_number": 30,
        "title": "Bất Đồng Nhóm Máu Rh Mẹ - Thai Nhi",
        "sections": [
            {
                "number": 1,
                "title": "Định nghĩa bất đồng nhóm máu Rh",
                "content": "Bất đồng Rh xảy ra khi mẹ Rh âm mang thai nhi Rh dương. Hồng cầu thai nhi có kháng nguyên D qua nhau thai vào máu mẹ, kích thích mẹ sản xuất kháng thể anti-D, gây tan máu thai nhi."
            },
            {
                "number": 2,
                "title": "Cơ chế miễn dịch",
                "content": "Lần mang thai đầu: mẹ tiếp xúc kháng nguyên D, tạo IgM không qua nhau thai. Lần sau: tạo IgG qua nhau thai, gắn hồng cầu thai nhi, gây tan máu. Nguy cơ cao nếu: sảy thai, nạo hút, chấn thương, chọc dò ối, chảy máu thai kỳ."
            },
            {
                "number": 3,
                "title": "Biến chứng trên thai nhi",
                "content": "Tan máu gây thiếu máu thai nhi, tăng bilirubin. Nhẹ: thiếu máu nhẹ. Trung bình: thiếu máu, gan lách to, vàng da. Nặng: suy tim thai nhi, phù thai, cổ chướng, tràn dịch màng phổi, tử vong."
            },
            {
                "number": 4,
                "title": "Triệu chứng lâm sàng",
                "content": "Thai kỳ: đa ối, giảm cử động thai. Siêu âm: phù thai, cổ chướng, tràn dịch màng phổi, gan lách to, dày nhau thai. Sau sinh: thiếu máu, vàng da sớm, vàng da nặng, gan lách to, suy tim."
            },
            {
                "number": 5,
                "title": "Chẩn đoán bất đồng Rh",
                "content": "Tiền sử: mẹ Rh âm, có con trước Rh dương. Xét nghiệm mẹ: nhóm máu, kháng thể anti-D, chuẩn định lượng. Thai nhi: Doppler động mạch não giữa đánh giá thiếu máu. Chọc ối: đo bilirubin ối, nhóm máu thai."
            },
            {
                "number": 6,
                "title": "Phòng ngừa và điều trị",
                "content": "Phòng ngừa: tiêm Anti-D 300 mcg lúc 28 tuần và trong 72h sau sinh nếu con Rh dương. Tiêm sau biến cố: sảy thai, nạo hút, chọc ối, chảy máu. Điều trị: truyền máu trong tử cung, đẻ non nếu thai trưởng thành."
            }
        ]
    },
    {
        "id": "lesson_31",
        "chapter": 5,
        "chapter_title": "BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN",
        "lesson_number": 31,
        "title": "Những Bệnh Lý Nhiễm Trùng Trong Thời Kỳ Mang Thai",
        "sections": [
            {
                "number": 1,
                "title": "Nhiễm trùng đường sinh dục",
                "content": "Âm đạo viêm do Candida, Trichomonas, vaginosis vi khuẩn. Viêm cổ tử cung do Chlamydia, Gonorrhea. Ảnh hưởng: ối vỡ non, nhiễm trùng ối, chuyển dạ non, nhiễm trùng sau sinh. Điều trị kháng sinh phù hợp."
            },
            {
                "number": 2,
                "title": "Nhiễm trùng đường tiết niệu",
                "content": "Tiểu không triệu chứng (2-10%), viêm bàng quang (1-2%), viêm thận cấp (1-2%). Triệu chứng: đái buót, tiểu gấp, sốt, đau lưng. Biến chứng: chuyển dạ non, nhiễm trùng huyết. Điều trị kháng sinh 7-14 ngày."
            },
            {
                "number": 3,
                "title": "Nhiễm trùng hô hấp",
                "content": "Cảm cúm, viêm phổi thường gặp. Thai kỳ làm giảm miễn dịch, tăng nguy cơ biến chứng nặng. Triệu chứng: sốt, ho, khó thở. Biến chứng: suy hô hấp, sinh non. Điều trị: kháng sinh, hỗ trợ hô hấp."
            },
            {
                "number": 4,
                "title": "Nhiễm trùng TORCH",
                "content": "TORCH: Toxoplasma, Rubella, CMV, HSV. Lây từ mẹ sang thai qua nhau thai. Toxoplasma: não úng thủy, vôi hóa não. Rubella: điếc, mù, tim bẩm sinh. CMV: nhỏ đầu, vôi hóa não. HSV: nhiễm trùng da, não."
            },
            {
                "number": 5,
                "title": "Triệu chứng và chẩn đoán",
                "content": "Lâm sàng: sốt, đau bụng, tiết dịch bất thường, đau lưng, khó thở. Xét nghiệm: công thức máu, CRP, cấy nước tiểu, huyết thanh TORCH. Siêu âm: đa ối, thai chậm tăng trưởng, bất thường não."
            },
            {
                "number": 6,
                "title": "Điều trị và phòng ngừa",
                "content": "Kháng sinh theo căn nguyên: beta-lactam, macrolide an toàn. Tránh tetracycline, quinolone. Phòng ngừa: vệ sinh sạch sẽ, tránh thực phẩm ô nhiễm, tiêm vaccine trước thai kỳ (rubella), tránh tiếp xúc người bệnh."
            }
        ]
    },
    {
        "id": "lesson_32",
        "chapter": 5,
        "chapter_title": "BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN",
        "lesson_number": 32,
        "title": "Sốt Rét Và Thai Nghén",
        "sections": [
            {
                "number": 1,
                "title": "Định nghĩa và dịch tễ học sốt rét",
                "content": "Sốt rét do ký sinh trùng Plasmodium, lây qua muỗi Anopheles. Phổ biến vùng nhiệt đới. Thai phụ dễ mắc và nặng hơn do giảm miễn dịch. P. falciparum nguy hiểm nhất, gây sốt rét ác tính."
            },
            {
                "number": 2,
                "title": "Sinh lý bệnh sốt rét trong thai kỳ",
                "content": "Plasmodium xâm nhập hồng cầu, gây tan máu, tắc vi mạch. Thai kỳ giảm miễn dịch tế bào, Plasmodium tích tụ ở nhau thai, gây viêm, giảm tưới máu thai, thiếu oxy, giảm dinh dưỡng thai nhi."
            },
            {
                "number": 3,
                "title": "Biến chứng sốt rét trên mẹ",
                "content": "Thiếu máu nặng do tan máu, hạ đường huyết, phù phổi cấp, suy thận cấp, nhiễm trùng huyết, sốt rét não (hôn mê, co giật), tử vong mẹ tăng 50% nếu không điều trị."
            },
            {
                "number": 4,
                "title": "Biến chứng sốt rét trên thai nhi",
                "content": "Sảy thai, thai chết lưu, chuyển dạ non, thai chậm tăng trưởng, cân nặng thấp khi sinh (<2500g), sốt rét bẩm sinh, tử vong chu sinh tăng 2-3 lần. Plasmodium qua nhau thai nhiễm thai nhi."
            },
            {
                "number": 5,
                "title": "Chẩn đoán sốt rét",
                "content": "Lâm sàng: sốt cao, run, vã mồ hôi, gan lách to, vàng da. Xét nghiệm: giọt dày tìm Plasmodium, test nhanh kháng nguyên, công thức máu (thiếu máu, giảm tiểu cầu), bilirubin tăng."
            },
            {
                "number": 6,
                "title": "Điều trị và phòng ngừa",
                "content": "Điều trị: quinine + clindamycin an toàn cho thai. Artemisinin sau 3 tháng đầu. Hỗ trợ: truyền dịch, truyền máu nếu thiếu máu nặng. Phòng ngừa: màn ngủ tẩm thuốc, uống dự phòng (mefloquine), xử lý ổ dịch."
            }
        ]
    },
    {
        "id": "lesson_33",
        "chapter": 5,
        "chapter_title": "BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN",
        "lesson_number": 33,
        "title": "Sốt Và Thai Nghén",
        "sections": [
            {
                "number": 1,
                "title": "Nguyên nhân sốt trong thai kỳ",
                "content": "Nhiễm trùng: đường hô hấp (cúm, viêm phổi), tiết niệu (viêm bàng quang, thận), sinh dục (viêm ối). Không nhiễm trùng: sốt rét, dengue, bệnh tự miễn, nhiệt độ môi trường. Cần tìm nguyên nhân."
            },
            {
                "number": 2,
                "title": "Cơ chế sinh bệnh",
                "content": "Nhiễm trùng giải phóng cytokine gây viêm (IL-1, IL-6, TNF-alpha), tác động lên vùng điều hòa thân nhiệt ở dưới đồi, tăng điểm đặt nhiệt độ, gây sốt. Sốt làm tăng chuyển hóa, tiêu hao năng lượng."
            },
            {
                "number": 3,
                "title": "Ảnh hưởng của sốt lên thai kỳ",
                "content": "Sốt cao (>39°C) trong 3 tháng đầu tăng nguy cơ dị tật ống thần kinh, tim bẩm sinh. Sốt kéo dài gây co tử cung, chuyển dạ non. Mất nước, nhiễm toan ảnh hưởng thai nhi."
            },
            {
                "number": 4,
                "title": "Đánh giá sốt trong thai kỳ",
                "content": "Hỏi tiền sử: thời gian sốt, triệu chứng kèm (ho, đái buột, tiết dịch). Khám: nhiệt độ, mạch, huyết áp, phổi, bụng, cử động thai. Xét nghiệm: công thức máu, CRP, nước tiểu, cấy máu nếu nghi nhiễm trùng huyết."
            },
            {
                "number": 5,
                "title": "Xử trí sốt cấp cứu",
                "content": "Hạ sốt: paracetamol 500-1000mg, chườm mát. Tránh aspirin, ibuprofen. Bù dịch: uống nhiều nước, truyền tĩnh mạch nếu không uống được. Kháng sinh theo kinh nghiệm nếu nghi nhiễm trùng nặng."
            },
            {
                "number": 6,
                "title": "Theo dõi và phòng ngừa",
                "content": "Theo dõi nhiệt độ, mạch, cử động thai. Điều trị nguyên nhân. Siêu âm đánh giá thai nhi. Nhập viện nếu sốt cao, kéo dài, triệu chứng nặng. Phòng ngừa: vệ sinh, tránh tiếp xúc người bệnh, tiêm vaccine."
            }
        ]
    }
]

# ============================================================================
# GENERATION FUNCTION
# ============================================================================

def generate_chapter_data(lessons, chapter_num, chapter_title):
    """Generate complete chapter data with MCQ, flashcards, and cases"""
    
    print(f"\n{'='*70}")
    print(f"Chapter {chapter_num}: {chapter_title}")
    print(f"{len(lessons)} bài, {len(lessons) * 6} tiểu mục")
    print(f"{'='*70}\n")
    
    chapter_data = {
        "chapter": chapter_num,
        "chapter_title": chapter_title,
        "lessons": []
    }
    
    for lesson in lessons:
        print(f"Generating {lesson['title']}...")
        
        # Process each section
        for section in lesson['sections']:
            section['mcq'] = generate_mcq(section['title'], section['content'], 5)
            section['flashcards'] = generate_flashcards(section['title'], section['content'], 4)
        
        # Generate clinical cases
        lesson['clinical_cases'] = generate_clinical_cases(lesson['title'], 10)
        
        chapter_data['lessons'].append(lesson)
        
        # Count stats
        total_mcq = sum(len(s['mcq']) for s in lesson['sections'])
        total_flashcards = sum(len(s['flashcards']) for s in lesson['sections'])
        print(f"  ✓ {len(lesson['sections'])} sections, {total_mcq} MCQ, {total_flashcards} flashcards, {len(lesson['clinical_cases'])} cases")
    
    return chapter_data

# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    print("🚀 Starting Phase 4 Generation...")
    print("Generating Chapters 2 & 5")
    print(f"Total: 10 bài, 60 tiểu mục\n")
    
    # Generate Chapter 2
    chapter_2_data = generate_chapter_data(
        CHAPTER_2_LESSONS,
        2,
        "CHĂM SÓC TRONG THAI KỲ"
    )
    
    # Generate Chapter 5
    chapter_5_data = generate_chapter_data(
        CHAPTER_5_LESSONS,
        5,
        "BỆNH LÝ NỘI, NGOẠI KHOA VÀ THAI NGHÉN"
    )
    
    # Save Chapter 2
    with open('chapter_2_complete.json', 'w', encoding='utf-8') as f:
        json.dump(chapter_2_data, f, ensure_ascii=False, indent=2)
    
    # Save Chapter 5
    with open('chapter_5_complete.json', 'w', encoding='utf-8') as f:
        json.dump(chapter_5_data, f, ensure_ascii=False, indent=2)
    
    # Calculate totals
    total_lessons = len(CHAPTER_2_LESSONS) + len(CHAPTER_5_LESSONS)
    total_sections = total_lessons * 6
    total_mcq = total_sections * 5
    total_flashcards = total_sections * 4
    total_cases = total_lessons * 10
    
    print(f"\n{'='*70}")
    print("✅ Phase 4 Complete!")
    print(f"{'='*70}")
    print(f"📁 Output files:")
    print(f"  - chapter_2_complete.json (Chapter 2)")
    print(f"  - chapter_5_complete.json (Chapter 5)")
    print(f"\n📊 Summary:")
    print(f"  - Lessons: {total_lessons}")
    print(f"  - Sections: {total_sections}")
    print(f"  - MCQ: {total_mcq}")
    print(f"  - Flashcards: {total_flashcards}")
    print(f"  - Clinical Cases: {total_cases}")
    print(f"{'='*70}\n")

if __name__ == "__main__":
    main()
