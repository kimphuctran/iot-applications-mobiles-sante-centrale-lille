# IoT và ứng dụng di động trong y tế thông minh

[English](README.md) · [Français](README.fr.md) · [Nederlands](README.nl.md) · **Tiếng Việt**

## Phòng thực hành cho chương trình Thạc sĩ MIAS tại Centrale Lille

**[Master Management de l’intelligence artificielle en santé (MIAS) — Centrale Lille](https://centralelille.fr/formation/masters/master-mias/)**  
Quản trị trí tuệ nhân tạo trong y tế

**[Kim Phuc Tran](https://sites.google.com/view/kim-phuc-tran)**, **ENSAIT – Université de Lille · GEMTEX**, thiết kế và giảng dạy học phần. Sinh viên vận dụng các nghiên cứu của giảng viên về AI công nghiệp, học lấy con người làm trung tâm, khả năng giải thích, học liên kết và hỗ trợ quyết định để khảo sát các vấn đề trong y tế.

[Mở phòng thực hành tiếng Việt](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi) · [Chương trình thạc sĩ chính thức](https://centralelille.fr/formation/masters/master-mias/) · [Trang của giảng viên](https://sites.google.com/view/kim-phuc-tran)

Năm bài thực hành kết nối tín hiệu, mô hình, quyết định và triển khai dự án. Mỗi bài có tham số điều chỉnh được, kết quả tính toán, đồ thị SVG, hướng dẫn phương pháp, câu hỏi diễn giải, nút đặt lại và chức năng xuất CSV hoặc JSON.

**Toàn bộ dữ liệu đều là dữ liệu mô phỏng hoặc giả định.** Bạn có thể dùng chúng để khảo sát phương pháp, so sánh kịch bản và thảo luận về các giả định.

## Chọn ngôn ngữ

Giao diện mặc định bằng tiếng Anh. Trình đơn **Ngôn ngữ** có tiếng Anh, Pháp, Hà Lan và Việt. Khi đổi ngôn ngữ, ứng dụng giữ lại tham số và câu trả lời của cả năm tình huống, tình huống đang chọn và các mục trợ giúp đã mở. Nhãn, đồ thị, phương pháp, phần mô tả hỗ trợ tiếp cận và giải thích trong tệp xuất đều theo ngôn ngữ đã chọn. Danh mục và notebook có bản tiếng Anh và tiếng Pháp.

[English](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=en) · [Français](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=fr) · [Nederlands](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=nl) · [Tiếng Việt](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi)

Để chia sẻ một bài thực hành bằng tiếng Việt, dùng `?lang=vi#case-N`. Lựa chọn ngôn ngữ chỉ nằm trong URL. Tham số và câu trả lời được giữ trong bộ nhớ của thẻ trình duyệt. Tên sách và liên kết nguồn công khai giữ nguyên bản gốc.

## Năm tình huống

| Tình huống | Bài thực hành tương tác | Thời lượng chính | Notebook tiếng Anh chạy độc lập |
|---|---|---|---|
| 1 | [Từ cảm biến đến phép đo có thể sử dụng](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi#case-1) | 20 phút | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/01_acquisition_iomt.ipynb) · [Tệp](notebooks/en/01_acquisition_iomt.ipynb) |
| 2 | [Hiệu năng phụ thuộc vào quần thể](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi#case-2) | 25 phút | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/02_validation_ia.ipynb) · [Tệp](notebooks/en/02_validation_ia.ipynb) |
| 3 | [HCLM và điều kiện cho phép hành động](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi#case-3) | 20 phút | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/03_hclm_decision.ipynb) · [Tệp](notebooks/en/03_hclm_decision.ipynb) |
| 4 | [Chia sẻ mô hình, giữ nguyên ý nghĩa dữ liệu](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi#case-4) | 25 phút | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/04_federation_fhir.ipynb) · [Tệp](notebooks/en/04_federation_fhir.ipynb) |
| 5 | [Thử nghiệm cần nguồn lực và bằng chứng](https://kimphuctran.github.io/iot-applications-mobiles-sante-centrale-lille/?lang=vi#case-5) | 20 phút | [Colab](https://colab.research.google.com/github/kimphuctran/iot-applications-mobiles-sante-centrale-lille/blob/master/notebooks/en/05_economie_evaluation.ipynb) · [Tệp](notebooks/en/05_economie_evaluation.ipynb) |

Các notebook có câu hỏi, lời giải ngắn có thể thu gọn và phần mở rộng tùy chọn. Từng notebook chạy độc lập và không nhập tệp từ GitHub. Bản gốc tiếng Pháp nằm trong `notebooks/`, bản tiếng Anh trong `notebooks/en/`.

## Dành cho sinh viên

1. Mở một bài thực hành và xem kết quả ban đầu.
2. Thay đổi một giả định, đọc hướng dẫn phương pháp và giải thích sự thay đổi.
3. Mở notebook trong Colab và chọn **Runtime → Run all**. Sau đó sửa ô chứa tham số rồi chạy lại những ô tiếp theo.

Giao diện không yêu cầu tài khoản hay khóa API. Colab có thể yêu cầu tài khoản Google để chạy notebook. Bạn cũng có thể chạy cùng tệp bằng Jupyter. Các thư viện cần dùng là NumPy, pandas, matplotlib và scikit-learn.

Notebook 2 huấn luyện một mô hình rừng ngẫu nhiên nhỏ trên dữ liệu cá nhân giả lập, so sánh cách chia tập theo cửa sổ thời gian với chia theo người và báo cáo ma trận nhầm lẫn cùng độ hiệu chuẩn cho quần thể kiểm thử mô phỏng. Phiên bản trên trình duyệt minh họa số lượng kỳ vọng và tác động của tỷ lệ hiện mắc, không huấn luyện mô hình.

Mỗi notebook tiếng Anh lưu dữ liệu vừa tạo và kết quả trong `outputs_case_N`. Bản tiếng Pháp dùng `sorties_cas_N`. Tải tệp từ mục **Files** của Colab. Bạn có thể thay đổi tham số mà không cần nhập kho mã. Các kiểm thử tham chiếu dùng kịch bản độc lập hoặc kiểm tra một tính chất của mô hình nên không áp đặt đáp án cố định cho sinh viên.

## Giá trị tham chiếu và giới hạn

| Tình huống | Kịch bản mặc định |
|---|---|
| 1 | Với 500 Hz trong 30 phút ở độ phân giải 16 bit, dữ liệu thô chiếm 1,8 MB, gồm 18.000 gói ứng dụng, mỗi gói 50 mẫu. Độ bao phủ kỳ vọng là 95%. Mô hình năng lượng chỉ xét bộ thu phát vô tuyến. |
| 2 | Với độ nhạy 90%, độ đặc hiệu 95% và tỷ lệ hiện mắc 1%, giá trị dự báo dương tính (PPV) xấp xỉ 15,38%. Khi số kết quả dương tính kỳ vọng bằng 0, PPV không xác định. |
| 3 | Mỗi ngày có 200 yêu cầu. Hai người làm việc 4 giờ mỗi người mỗi ngày, mỗi lượt xem xét mất 3 phút. Công suất là 160 lượt mỗi ngày và tỷ lệ tải là 1,25. Tỷ lệ này vượt ngưỡng 0,9 của bài tập nên không thể chuyển quyết định sang bước xem xét sau. |
| 4 | Với quy mô 100/300/600 và các mức cập nhật +0,02/+0,04/−0,01, trung bình có trọng số là 0,008. Khi bỏ trung tâm C, kết quả là 0,035. Nếu không có người tham gia thì không tính được trung bình. |
| 5 | Nhu cầu là 10 giờ mỗi ngày, nguồn lực sẵn có là 8 giờ. Mỗi năm thiếu 500 giờ và năm đầu cần nguồn lực trị giá 161.500 €. Nếu mỗi người có ba sự kiện mỗi ngày, nhu cầu tăng lên 217.750 € và thiếu 1.750 giờ. |

Bộ kiểm tra FHIR cục bộ xét bốn điều kiện gồm 5.000 giá trị, chu kỳ 2 ms, đơn vị mV và không có mâu thuẫn giữa `value[x]` với `dataAbsentReason`. Cần kiểm tra thêm tính phù hợp với FHIR R4, các hồ sơ đặc tả, thuật ngữ và tham chiếu Patient/Device. Tệp xuất cố ý giữ lại những điểm không nhất quán mà sinh viên chọn trong bài tập.

Các ngưỡng HCLM về chất lượng, độ mới của dữ liệu, tải công việc và kiểm toán là giả định của bài tập. Cận sai số và cận trễ là đầu vào của mô hình. Việc ước lượng các cận này cần quy trình kiểm toán riêng. Thẩm quyền chuyên môn là điều kiện được quy định rõ. Mọi điều kiện phải cùng thỏa mãn. Điểm cao không bù được bằng chứng hết hiệu lực hoặc phương án bất khả thi. HCLM liên kết bằng chứng, thẩm quyền và năng lực xử lý.

## Chạy trang web trên máy cá nhân

Chạy lệnh sau tại thư mục gốc của kho mã.

```bash
python -m http.server 8000
```

Mở `http://localhost:8000/?lang=vi`. Máy chủ HTTP cho phép tải tệp JSON. Trình duyệt có thể chặn tệp nếu bạn mở trực tiếp `index.html` bằng `file://`.

Trang dùng HTML tĩnh, CSS và JavaScript thuần. Không cần bước biên dịch, máy chủ ứng dụng, CDN, công cụ theo dõi, phông chữ bên ngoài hay dịch vụ AI. Các yêu cầu tự động chỉ tải tệp cùng trang. Liên kết đến Colab, GitHub và nguồn tài liệu chỉ mở khi bạn chọn.

## Tệp và bảo trì

- `data/module_index.json` — Siêu dữ liệu, năm điểm neo cố định, hai đường dẫn notebook, kho mã và nhánh **master**, liên kết chương trình học và giảng viên.
- `assets/models.js` — Mô hình tính toán dùng chung cho bốn ngôn ngữ.
- `assets/content.js` — Nội dung giảng dạy gốc bằng tiếng Pháp.
- `assets/i18n.js` — Bản dịch và nội dung trang bằng bốn ngôn ngữ.
- `assets/lab.js` và `assets/lab.css` — Điều khiển, đồ thị, chọn ngôn ngữ và hỗ trợ tiếp cận.
- `notebooks/` và `notebooks/en/` — Notebook tiếng Pháp và tiếng Anh chạy độc lập.
- `data/books_catalogue.json` — 26 mục sách công khai với tình trạng xuất bản, mô tả tiếng Anh và tên gốc.
- `law/legal.json` — 30 văn bản pháp lý và hướng dẫn có ghi ngày, kèm bản dịch tiếng Anh. Rà soát trước khi triển khai.
- `tools/build_notebooks.py` — Mã tạo notebook tiếng Pháp.
- `tools/execute_notebooks.py` và `tools/execute_notebooks_en.py` — Chạy cục bộ các ô Python và lưu văn bản, bảng, hình mà không cần nhân thực thi qua mạng.
- `tools/translate_notebooks_en.py` — Mã tạo và dịch notebook tiếng Anh, giữ nguyên phép tính.
- `tests/` — Kiểm thử trường hợp biên, ngôn ngữ và siêu dữ liệu.

Kho mã không phân phối bản thảo sách hoặc tài liệu riêng tư. Danh mục phân biệt sách đã xuất bản, đang in, sắp xuất bản và bản thảo hoặc đề xuất. Tài liệu của bên thứ ba giữ nguyên quyền và giấy phép tương ứng.

## Kiểm tra

```bash
npm test
python -m pip install -r requirements.txt
python tools/execute_notebooks.py
python tools/execute_notebooks_en.py
```

Các kiểm thử xét công suất bằng 0, không có trung tâm tham gia, PPV không xác định, mất toàn bộ gói, bão hòa vô tuyến, chuẩn hóa lại, dữ liệu quan sát mâu thuẫn và phép tính chi phí. Báo cáo cục bộ nằm trong `.validation/` và không được công bố.

Kiểm thử ngôn ngữ kiểm tra các trường thay thế, siêu dữ liệu đã dịch và việc giữ tham số cùng câu trả lời khi đổi ngôn ngữ. Trên trình duyệt cần kiểm tra thêm bố cục, tiêu điểm, điều hướng bằng bàn phím và tải tệp ở cả bốn ngôn ngữ.

## Dữ liệu và khả năng tiếp cận

Mô phỏng không gửi tham số hoặc ghi chú ra ngoài. Trạng thái chỉ nằm trong bộ nhớ của thẻ. Báo cáo JSON có câu trả lời tự do khi sinh viên chọn xuất báo cáo. Tệp CSV chứa kết quả tính từ dữ liệu mô phỏng của kịch bản.

Dùng phím mũi tên, Home và End để chuyển tình huống. Ô nhập có nhãn, đồ thị SVG có tiêu đề và mô tả. Kết quả chính cũng có ở dạng văn bản hoặc bảng. Trạng thái được biểu thị bằng chữ và màu. Trang thích ứng với màn hình nhỏ và tùy chọn giảm chuyển động. Khi đổi ngôn ngữ, trang cập nhật ngôn ngữ tài liệu và các mô tả hỗ trợ tiếp cận.

## Nguồn, trích dẫn và giấy phép

Notebook và giao diện liên kết tới HL7 FHIR R4, McMahan và cộng sự (2017), scikit-learn, Guo và cộng sự (2017), IMDRF, DECIDE-AI và nghiên cứu của giảng viên. Dùng `CITATION.cff` để trích dẫn phòng thực hành và trích dẫn ấn phẩm gốc khi sử dụng phương pháp tương ứng.

- Mã Python và JavaScript dùng giấy phép **MIT**. Xem [LICENSE](LICENSE).
- Văn bản và hình minh họa giảng dạy gốc dùng **CC BY 4.0**. Xem [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- Nguồn trích dẫn của bên thứ ba tuân theo quyền và giấy phép của tác giả và nhà xuất bản tương ứng.
