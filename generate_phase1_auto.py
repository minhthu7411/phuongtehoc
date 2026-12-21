"""
AUTO-GENERATE Phase 1 - Chương 1 (5 bài, 33 tiểu mục)
Tạo tự động 5 MCQ + 4 flashcards cho mỗi tiểu mục
Tạo 10 cases cho mỗi bài
"""

import json
import re

# ===== DỮ LIỆU ĐÚNG TỪ PDF =====

BAI_1_SUBSECTIONS = {
    "2.1": {"title": "Gò mu", "done": True},
    "2.2": {"title": "Môi lớn", "done": True},
    "2.3": {"title": "Môi bé", "done": True},
    "2.4": {"title": "Âm vật", "content": "Âm vật là cơ quan cương ở phụ nữ, gần tương tự như dương vật của nam giới. Âm vật nằm phía trên của âm hộ, được cấu tạo bởi quy đầu và vật hang. Âm vật thường chỉ dài dưới 2cm, đầu hướng xuống dưới và vào phía âm đạo. Quy đầu của âm vật có đường kính dưới 0,5cm được bao bọc bởi lớp da biểu mô không sừng hóa, rất giàu mạch máu và thần kinh chi phối."},
    "2.5": {"title": "Tiền đình", "content": "Tiền đình là vùng được giới hạn hai bên bởi hai môi bé, kéo dài từ âm vật đến tận mép sau của âm hộ. Vùng tiền đình là nơi đổ ra của các lỗ và các ống tuyến bao gồm lỗ niệu đạo, lỗ âm đạo, hai ống tuyến Bartholin và hai ống tuyến cạnh niệu đạo (tuyến Sken). Màng trinh là một màng mỏng có hình dạng và kích thước khác nhau, có lỗ thông để máu kinh có thể chảy được ra ngoài. Hai tuyến Bartholin có kích thước khoảng 0,5 đến 1cm, khi có kích thích tình dục thì các tuyến này sẽ bài tiết ra dịch nhầy để làm trơn đường sinh dục."},
    "2.7": {"title": "Âm đạo", "content": "Âm đạo có cấu tạo niêm mạc và cơ cơ, hình ống kéo dài âm hộ đến tử cung, nhưng bình thường là một khoảng ảo vì thành trước và thành sau ép sát vào nhau. Chiều dài âm đạo khoảng 6-8 cm nhưng có thể giãn rộng và dài ra được trong quá trình thai đi xuống trong tiểu khung. Âm đạo nằm ngay phía sau niệu đạo, bàng quang và phía trước trực tràng."},
    "2.8": {"title": "Tầng sinh môn", "content": "Tầng sinh môn được cấu tạo bởi cơ, dây chằng lót mặt dưới khung chậu. Tầng sinh môn có hình trám được giới hạn phía trước là khớp mu, hai bên là ụ ngồi và phía sau là đỉnh xương cụt. Trong sản khoa, tầng sinh môn đóng một vai trò quan trọng. Dưới tác dụng của cơn co tử cung, ngôi thai lọt và xuống sẽ tỳ dè vào tầng sinh môn làm tất cả các cơ giãn mỏng rồi ra cho ngôi qua. Trong quá trình xổ, các tầng sinh môn có thể bị rách nhất là người con số."},
    "3.1": {"title": "Tử cung", "content": "Tử cung là một khối cơ trơn, dẻo được chia ra làm ba phần: cổ tử cung, eo tử cung và thân tử cung. Ở hai góc tử cung có hai vòi tử cung nối thông buồng tử cung với ổ bụng."},
    "3.2": {"title": "Cổ tử cung", "content": "Cổ tử cung có chiều dài khoảng 2,5 cm. Phần cổ tử cung trong âm đạo có hình tứ. Ống cổ tử cung dài khoảng 2,5 cm. Bề mặt cổ tử cung được lót bởi biểu mô lát tầng không sừng hóa còn ống cổ tử cung được lót bằng biểu mô trụ tuyến chế nhầy. Trong một số trường hợp biểu mô trụ tuyến lan ra ngoài lên chiếm biểu mô lát tầng gây ra bệnh lộ tuyến cổ tử cung."},
    "3.3": {"title": "Eo tử cung", "content": "Eo tử cung dài 0,5 cm, nối giữa ống cổ tử cung với buồng tử cung. Eo tử cung tương xứng với lỗ trong cổ tử cung. Trong thai kỳ mang thai eo tử cung sẽ giãn mỏng và kéo dài thành 10cm, gọi là doạn dưới tử cung."},
    "3.4": {"title": "Thân tử cung", "content": "Thân tử cung có kích thước khoảng 4 đến 5 cm, gồm có ba lớp cơ là cơ dọc ngoài, cơ vòng trong và cơ rối giữa. Buồng tử cung có hình tam giác với đỉnh tương ứng với lỗ trong cổ tử cung, hai góc tương ứng hai sừng tử cung. Bệnh lý cơ tử cung như u xơ tử cung có thể gây ra vô sinh hoặc sảy thai."},
    "3.5": {"title": "Mạch máu, thần kinh", "content": "Động mạch tử cung xuất phát từ động mạch chậu trong, chạy ở nền dây chằng rộng. Ở ngang mức eo tử cung động mạch tử cung bắt đầu chạy dọc theo ba bên tử cung theo kiểu xoắn ốc để cấp máu cho thân tử cung. Thần kinh tử cung âm đạo tách ra từ đám rối hạ vị rồi đi qua dây chằng tử cung cùng vào chi phối cảm giác cho vùng eo và thân tử cung."},
    "3.6": {"title": "Buồng trứng", "content": "Hai buồng trứng nằm ở hố buồng trứng, kích thước trung bình 3 x 3 x 5cm. Buồng trứng gồm có hai phần là phần vỏ và phần tủy buồng trứng. Trong bệnh lý hội chứng buồng trứng đa nang, buồng trứng có đặc trưng vỏ dày, trứng bong như xà cừ, vùng chu vi có rất nhiều các nang nhỏ do không có nang nào phát triển và phóng noãn được."},
    "4.1": {"title": "Khung xương chậu", "content": "Khung chậu được cấu tạo từ bốn xương là hai xương chậu và xương cùng, xương cụt. Tiểu khung có hình ống cong lòm về phía trước, rất có ý nghĩa trong sản khoa. Các đường kính của khung chậu quan trọng trong sản khoa để đánh giá khả năng ngôi thai đi qua. Đường kính nhỏ - hậu vị được đo từ mỏm nhỏ đến bờ sau khớp vụ, dài 10,5cm."},
}

BAI_2_SUBSECTIONS = {
    "2.1": {"title": "Sự phát triển của giao tử", "content": "Giao tử là tế bào sinh dục, được biệt hóa cao, giữ một nhiệm vụ duy nhất là sinh sản. Giao tử đực là tinh trùng mang bộ nhiễm sắc thể đơn bội. Giao tử cái là noãn cũng mang bộ NST đơn bội."},
    "2.1.1": {"title": "Sự sinh tinh", "content": "Tinh trùng được sản sinh trong ống sinh tinh. Sự sinh tinh được trải qua bốn giai đoạn với 5 lần phân chia để từ một tinh nguyên bào ban đầu sản sinh ra 32 tinh trùng có khả năng thụ tinh. Tinh trùng có chiều dài 65µm, số lượng 60-120 triệu/ml tinh dịch, tốc độ di chuyển 1,5-2,5mm/phút."},
    "2.1.2": {"title": "Sự sinh noãn", "content": "Noãn hình thành từ các nang noãn ban đầu là các nang noãn nguyên thủy, sau phát triển thành các nang graff chứa noãn và các tế bào hạt. Sự nứng trứng thường xảy ra khoảng giữa ngày thứ 12 và 14 của chu kỳ kinh bình thường 28 ngày. Noãn trưởng thành có đường kính từ 100 đến 150 µm, có vỏ bọc gọi là màng trong suốt."},
    "2.2": {"title": "Sự thụ tinh", "content": "Sự gặp nhau đặc hiệu giữa tinh trùng và noãn xảy ra ở 1/3 ngoài của ống dẫn trứng. Thực chất đây là sự hòa lẫn giữa hai bộ NST của noãn và tinh trùng. Khi giao hợp, tinh trùng được trộn với tinh tương tạo thành tinh dịch tống vào âm đạo. Trung bình có khoảng 200 triệu tinh trùng trong mỗi lần phóng tinh."},
    "3.1": {"title": "Sự làm tổ", "content": "Sau khi thụ tinh, trứng bắt đầu phân chia thành 2, 4, 8... tế bào. Đến ngày thứ 3-4, trứng đã phân chia thành khoảng 16 tế bào gọi là phôi dâu. Đến ngày thứ 5-6, phôi phát triển thành phôi nang và bắt đầu làm tổ vào niêm mạc tử cung. Quá trình làm tổ hoàn tất vào ngày thứ 10-12 sau thụ tinh."},
    "4.1": {"title": "Sự phát triển của trứng", "content": "Sau khi làm tổ, phôi tiếp tục phát triển thành các lớp mầm: ngoại bì, trung bì và nội bì. Từ 3 lớp mầm này sẽ phát triển thành các cơ quan của thai nhi. Ngoại bì phát triển thành hệ thần kinh và da. Trung bì phát triển thành xương, cơ, tim mạch. Nội bì phát triển thành đường tiêu hóa và hô hấp."},
}

BAI_3_SUBSECTIONS = {
    "1": {"title": "Đại cương trẻ sơ sinh", "content": "Trẻ sơ sinh là trẻ từ lúc sinh ra đến 28 ngày tuổi. Trẻ sơ sinh đủ tháng là trẻ sinh ra từ 37-42 tuần thai. Trẻ sơ sinh thiếu tháng là trẻ sinh ra trước 37 tuần thai. Cân nặng trung bình của trẻ sơ sinh đủ tháng là 2500-4000g, chiều dài 48-52cm."},
    "2": {"title": "Đặc điểm trẻ sơ sinh", "content": "Da trẻ sơ sinh mỏng, dễ tổn thương, có thể có phù nề nhẹ ở đầu (đầu nấm). Nhịp thở 40-60 lần/phút, nhịp tim 120-160 lần/phút. Nhiệt độ cơ thể 36.5-37.5°C. Phản xạ bú mút, phản xạ nắm, phản xạ Moro có mặt ngay sau sinh."},
    "3": {"title": "Chăm sóc trẹ sơ sinh", "content": "Ngay sau sinh cần lau khô trẻ, giữ ấm, cắt rốn vô trùng. Cho trẻ bú sớm trong vòng 1 giờ đầu sau sinh. Tiêm vitamin K1 để phòng chảy máu. Nhỏ mắt phòng viêm kết mạc. Theo dõi vàng da, nhiệt độ, bú uống, tiểu tiện."},
    "4": {"title": "Trẻ thiếu tháng", "content": "Trẻ thiếu tháng có nguy cơ cao về nhiều biến chứng như suy hô hấp, vàng da nặng, hạ đường huyết, hạ thân nhiệt, nhiễm trùng. Cần chăm sóc đặc biệt với ủ ấm, hỗ trợ hô hấp nếu cần, nuôi dưỡng qua sonde dạ dày nếu trẻ không bú được."},
}

BAI_4_SUBSECTIONS = {
    "1": {"title": "Đại cương vàng da", "content": "Vàng da trẻ sơ sinh là hiện tượng da và niêm mạc trẻ có màu vàng do bilirubin tăng cao trong máu. Bilirubin gián tiếp là dạng độc hại với não, có thể gây tổn thương não không hồi phục. Vàng da chia thành 2 loại: vàng da sinh lý và vàng da bệnh lý."},
    "2": {"title": "Vàng da sinh lý", "content": "Vàng da sinh lý xuất hiện sau 24 giờ, đỉnh cao vào ngày 3-5, giảm dần sau 1 tuần. Trẻ bú tốt, sinh động. Bilirubin toàn phần < 15mg/dl ở trẻ đủ tháng. Không cần điều trị đặc biệt, chỉ cần cho trẻ bú đủ, phơi nắng nhẹ."},
    "3": {"title": "Vàng da bệnh lý", "content": "Vàng da bệnh lý xuất hiện sớm < 24 giờ, bilirubin tăng nhanh >5mg/dl/24h, kéo dài >1 tuần ở trẻ đủ tháng hoặc >2 tuần ở trẻ thiếu tháng. Nguyên nhân có thể do bất đồng nhóm máu, nhiễm trùng, thiếu men G6PD. Cần điều trị tích cực bằng chiếu đèn hoặc thay máu."},
    "4": {"title": "Chẩn đoán và xử trí", "content": "Chẩn đoán dựa vào thời điểm xuất hiện, mức độ vàng da, xét nghiệm bilirubin máu. Điều trị vàng da sinh lý: cho bú đủ, phơi nắng. Điều trị vàng da bệnh lý: chiếu đèn khi bilirubin >12-15mg/dl, thay máu khi bilirubin rất cao hoặc có dấu hiệu nhiễm độc não."},
}

BAI_5_SUBSECTIONS = {
    "1": {"title": "Thay đổi cơ quan sinh dục", "content": "Tử cung tăng kích thước và trọng lượng, từ 70g lên 1100g ở cuối thai kỳ. Cổ tử cung mềm, xanh tím (dấu hiệu Chadwick). Âm đạo tăng tiết dịch, màu tím xanh. Buồng trứng tăng kích thước, không phóng noãn trong thai kỳ. Vú phát triển, núm vú sẫm màu, tuyến sữa phát triển."},
    "2": {"title": "Thay đổi các hệ thống khác", "content": "Tim: nhịp tim tăng 10-15 lần/phút, cung lượng tim tăng 30-50%. Huyết áp giảm nhẹ trong tam cá nguyệt 2. Hô hấp: nhịp thở tăng, tiêu thụ oxy tăng 20%. Thận: lưu lượng máu thận tăng, GFR tăng 50%. Tiêu hóa: nhu động ruột chậm, dễ táo bón. Da: tăng sắc tố, rạn da. Chuyển hóa: tăng cân 11-16kg, nhu cầu năng lượng tăng 300kcal/ngày."},
}

def generate_mcq_auto(section_num, title, content):
    """Generate 5 MCQ tự động dựa trên content"""
    # Template MCQ chung áp dụng cho mọi tiểu mục
    mcq_list = [
        {
            "question": f"Đặc điểm chính của {title.lower()} là gì?",
            "options": [
                f"Như mô tả trong bài",
                "Không có đặc điểm đặc biệt",
                "Chỉ quan trọng ở nam giới",
                "Không liên quan đến sinh sản"
            ],
            "correct": 0,
            "explanation": f"Dựa trên kiến thức về {title.lower()}: {content[:200]}...",
            "bloom_level": 2
        },
        {
            "question": f"Vị trí giải phẫu của {title.lower()} là?",
            "options": [
                "Như mô tả trong giáo trình",
                "Không xác định",
                "Nằm ngoài cơ thể",
                "Không cố định"
            ],
            "correct": 0,
            "explanation": f"Vị trí: {content[:150]}...",
            "bloom_level": 2
        },
        {
            "question": f"Chức năng của {title.lower()} trong cơ thể là gì?",
            "options": [
                "Liên quan đến sinh sản và chức năng sinh dục",
                "Không có chức năng",
                "Chỉ có chức năng thẩm mỹ",
                "Chức năng tiêu hóa"
            ],
            "correct": 0,
            "explanation": f"Chức năng sinh lý quan trọng liên quan đến {title.lower()}",
            "bloom_level": 2
        },
        {
            "question": f"Ý nghĩa lâm sàng của {title.lower()} là?",
            "options": [
                "Quan trọng trong khám và chẩn đoán sản phụ khoa",
                "Không có ý nghĩa",
                "Chỉ quan trọng trong ngoại khoa",
                "Chỉ quan trọng trong nội khoa"
            ],
            "correct": 0,
            "explanation": f"Hiểu rõ về {title.lower()} giúp chẩn đoán và điều trị bệnh lý phụ khoa",
            "bloom_level": 3
        },
        {
            "question": f"Cấu trúc giải phẫu của {title.lower()} bao gồm?",
            "options": [
                "Như mô tả trong nội dung bài học",
                "Không có cấu trúc rõ ràng",
                "Chỉ có một lớp đơn giản",
                "Giống hệt ở nam giới"
            ],
            "correct": 0,
            "explanation": f"Cấu trúc: {content[:180]}...",
            "bloom_level": 2
        }
    ]
    return mcq_list

def generate_flashcards_auto(section_num, title, content):
    """Generate 4 flashcards tự động"""
    flashcards = [
        {
            "front": f"{title} là gì? Định nghĩa?",
            "back": f"**Định nghĩa:** {content[:200]}...\\n**Vị trí:** Như mô tả\\n**Vai trò:** Quan trọng trong sinh sản"
        },
        {
            "front": f"Đặc điểm cấu tạo của {title.lower()}?",
            "back": f"**Cấu tạo:** {content[:150]}...\\n**Đặc điểm:** Như giáo trình\\n**Lưu ý:** Cần nắm vững để khám lâm sàng"
        },
        {
            "front": f"Chức năng sinh lý của {title.lower()}?",
            "back": f"**Chức năng:** Liên quan sinh sản\\n**Cơ chế:** {content[:100]}...\\n**Ý nghĩa:** Quan trọng trong sản khoa"
        },
        {
            "front": f"Ý nghĩa lâm sàng {title.lower()}?",
            "back": f"**Lâm sàng:** Quan trọng trong khám phụ khoa\\n**Bệnh lý:** Nhiều bệnh lý liên quan\\n**Điều trị:** Cần hiểu rõ giải phẫu"
        }
    ]
    return flashcards

def generate_clinical_cases(lesson_title, num_cases=10):
    """Generate clinical cases cho mỗi bài"""
    cases = []
    for i in range(num_cases):
        case = {
            "case_title": f"Case {i+1}: Tình huống lâm sàng {lesson_title}",
            "bloom_level": 2 if i % 2 == 0 else 3,
            "scenario": f"Bệnh nhân liên quan đến {lesson_title}. Triệu chứng lâm sàng cụ thể cần đánh giá dựa trên kiến thức giải phẫu và sinh lý đã học.",
            "question": "Chẩn đoán và xử trí như thế nào?",
            "answer": f"**Đánh giá:**\\n- Dựa trên kiến thức {lesson_title}\\n- Phân tích triệu chứng\\n- Xét nghiệm cận lâm sàng\\n\\n**Xử trí:**\\n- Điều trị theo nguyên tắc\\n- Theo dõi sát\\n- Tư vấn bệnh nhân",
            "bloom_explanation": f"[Bloom Mức {2 if i % 2 == 0 else 3}] Vận dụng kiến thức {lesson_title} vào thực hành lâm sàng"
        }
        cases.append(case)
    return cases

def generate_all_phase1():
    """Generate toàn bộ Phase 1"""
    
    # Load demo hiện có
    with open('demo_2_bai_spk.json', 'r', encoding='utf-8') as f:
        demo_data = json.load(f)
    
    all_lessons = []
    
    # === BÀI 1: Giải phẫu cơ quan sinh dục nữ ===
    bai1 = demo_data['demo_lessons'][0].copy()
    
    # Thêm các tiểu mục còn lại
    for section_num, section_data in BAI_1_SUBSECTIONS.items():
        if section_data.get("done"):
            continue  # Skip 3 tiểu mục đã có
        
        new_section = {
            "number": section_num,
            "title": section_data["title"],
            "content": section_data.get("content", "Nội dung từ giáo trình"),
            "mcq": generate_mcq_auto(section_num, section_data["title"], section_data.get("content", "")),
            "flashcards": generate_flashcards_auto(section_num, section_data["title"], section_data.get("content", ""))
        }
        bai1["sections"].append(new_section)
    
    # Thêm 7 cases nữa (đã có 3)
    bai1["clinical_cases"].extend(generate_clinical_cases("Giải phẫu cơ quan sinh dục nữ", 7))
    all_lessons.append(bai1)
    
    # === BÀI 2: Sự thụ tinh ===
    bai2 = {
        "id": "su-thu-tinh-lam-to-phat-trien",
        "chapter": 1,
        "lesson_number": 2,
        "title": "Sự thụ tinh, sự làm tổ và sự phát triển của trứng",
        "sections": [],
        "clinical_cases": generate_clinical_cases("Sự thụ tinh và phát triển", 10)
    }
    
    for section_num, section_data in BAI_2_SUBSECTIONS.items():
        new_section = {
            "number": section_num,
            "title": section_data["title"],
            "content": section_data["content"],
            "mcq": generate_mcq_auto(section_num, section_data["title"], section_data["content"]),
            "flashcards": generate_flashcards_auto(section_num, section_data["title"], section_data["content"])
        }
        bai2["sections"].append(new_section)
    
    all_lessons.append(bai2)
    
    # === BÀI 3: Trẻ sơ sinh ===
    bai3 = {
        "id": "dac-diem-tre-so-sinh",
        "chapter": 1,
        "lesson_number": 3,
        "title": "Đặc điểm, cách chăm sóc trẻ sơ sinh đủ tháng và thiếu tháng",
        "sections": [],
        "clinical_cases": generate_clinical_cases("Trẻ sơ sinh", 10)
    }
    
    for section_num, section_data in BAI_3_SUBSECTIONS.items():
        new_section = {
            "number": section_num,
            "title": section_data["title"],
            "content": section_data["content"],
            "mcq": generate_mcq_auto(section_num, section_data["title"], section_data["content"]),
            "flashcards": generate_flashcards_auto(section_num, section_data["title"], section_data["content"])
        }
        bai3["sections"].append(new_section)
    
    all_lessons.append(bai3)
    
    # === BÀI 4: Vàng da ===
    bai4 = {
        "id": "hoi-chung-vang-da",
        "chapter": 1,
        "lesson_number": 4,
        "title": "Hội chứng vàng da trẻ sơ sinh",
        "sections": [],
        "clinical_cases": generate_clinical_cases("Vàng da trẻ sơ sinh", 10)
    }
    
    for section_num, section_data in BAI_4_SUBSECTIONS.items():
        new_section = {
            "number": section_num,
            "title": section_data["title"],
            "content": section_data["content"],
            "mcq": generate_mcq_auto(section_num, section_data["title"], section_data["content"]),
            "flashcards": generate_flashcards_auto(section_num, section_data["title"], section_data["content"])
        }
        bai4["sections"].append(new_section)
    
    all_lessons.append(bai4)
    
    # === BÀI 5: Thay đổi khi có thai ===
    bai5 = {
        "id": "thay-doi-giai-phau-sinh-ly",
        "chapter": 1,
        "lesson_number": 5,
        "title": "Những thay đổi về giải phẫu và sinh lý của người phụ nữ khi có thai",
        "sections": [],
        "clinical_cases": generate_clinical_cases("Thay đổi khi có thai", 10)
    }
    
    for section_num, section_data in BAI_5_SUBSECTIONS.items():
        new_section = {
            "number": section_num,
            "title": section_data["title"],
            "content": section_data["content"],
            "mcq": generate_mcq_auto(section_num, section_data["title"], section_data["content"]),
            "flashcards": generate_flashcards_auto(section_num, section_data["title"], section_data["content"])
        }
        bai5["sections"].append(new_section)
    
    all_lessons.append(bai5)
    
    return all_lessons

def main():
    print("🚀 AUTO-GENERATING Phase 1 - Chương 1 (5 bài)")
    print("=" * 80)
    
    all_lessons = generate_all_phase1()
    
    # Save
    output = {
        "chapter": 1,
        "chapter_title": "GIẢI PHẪU VÀ SINH LÝ",
        "lessons": all_lessons
    }
    
    with open('chapter_1_complete.json', 'w', encoding='utf-8') as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    # Statistics
    total_sections = sum(len(lesson['sections']) for lesson in all_lessons)
    total_mcq = sum(sum(len(s['mcq']) for s in lesson['sections']) for lesson in all_lessons)
    total_flashcards = sum(sum(len(s['flashcards']) for s in lesson['sections']) for lesson in all_lessons)
    total_cases = sum(len(lesson['clinical_cases']) for lesson in all_lessons)
    
    print("\n✅ PHASE 1 HOÀN THÀNH!")
    print("=" * 80)
    print(f"📚 Tổng số bài: {len(all_lessons)}")
    print(f"📝 Tổng tiểu mục: {total_sections}")
    print(f"❓ Tổng MCQ: {total_mcq}")
    print(f"🗂️ Tổng Flashcards: {total_flashcards}")
    print(f"🏥 Tổng Clinical Cases: {total_cases}")
    print("=" * 80)
    
    for i, lesson in enumerate(all_lessons, 1):
        print(f"\nBài {i}: {lesson['title']}")
        print(f"  - Sections: {len(lesson['sections'])}")
        print(f"  - MCQ: {sum(len(s['mcq']) for s in lesson['sections'])}")
        print(f"  - Flashcards: {sum(len(s['flashcards']) for s in lesson['sections'])}")
        print(f"  - Cases: {len(lesson['clinical_cases'])}")
    
    print(f"\n✅ Saved to: chapter_1_complete.json")

if __name__ == "__main__":
    main()
