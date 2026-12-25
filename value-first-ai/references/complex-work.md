# Quy trình mở rộng: công việc phức tạp và hiệu quả dài hạn

## 1. Hợp đồng công việc tối giản

Ghi gọn trong hệ thống trạng thái dự án đang dùng (không lập hệ thống mới chỉ vì skill):

- Mục tiêu/đầu ra và người hưởng lợi; điều gì không thuộc phạm vi.
- Nguồn chuẩn và phiên bản hiện hành; các giới hạn, quyền hạn, HOLD.
- Tiêu chí bắt buộc, cách kiểm chứng và mức rủi ro.
- Ngân sách thực tế nếu được cấp: thời gian, token hoặc tiền, concurrency, các thao tác có chi phí. Nếu không biết con số, đặt phạm vi và điểm xem xét lại; không bịa số liệu hoặc đòi cung cấp ngân sách cho mọi nhiệm vụ.
- Các bước phụ thuộc, ai sở hữu, tình trạng, điều kiện dừng.

Chỉ phân rã khi giúp thực thi. Tạo lát cắt nhỏ, hoàn chỉnh và có thể nghiệm thu. Giữ mọi mục chưa xong; không đánh dấu hoàn thành do đã hết một phiên. Nếu scope vượt ngân sách, đề xuất ưu tiên hoặc cắt hạng mục tùy chọn, không cắt yêu cầu an toàn bắt buộc.

## 2. Nguồn chuẩn, checkpoint, kiểm tra theo thay đổi

- Chọn nguồn sự thật phù hợp: Git HEAD + chính sách kho mã cho dự án, cấu hình/runtime/log thực cho vận hành, tài liệu và dữ liệu hiện hành cho nghiên cứu. Không mặc định mọi dự án dùng cùng công cụ.
- Khi tiếp quản, tra trạng thái gần nhất và phần thay đổi; xác minh phiên/claim trước khi giành việc. Không làm lại nhiệm vụ đã đạt tiêu chí.
- Lưu checkpoint đủ để tái lập: mục tiêu/scope, nguồn/phiên bản, claim/owner, thay đổi, quyết định và lý do, bằng chứng + điều kiện hiệu lực, phần chưa xong, blocker, bước tiếp theo, giới hạn còn hiệu lực.
- Nếu có sẵn ADR, task register, CI hay issue tracker thì cập nhật chính nơi đó, không tạo bản sao cạnh tranh.
- Map ảnh hưởng của diff: module gọi/được gọi, config/env, schema, permission, dependency, queue, UI và contract/API có liên quan. Chọn kiểm thử dựa trên ảnh hưởng và mức hậu quả. Kiểm tra rộng tại milestone/release, khi dependency hoặc môi trường đổi rộng, hoặc xuất hiện dấu hiệu lỗi hệ thống.
- Ghi kết quả PASS / FAIL / NOT RUN / BLOCKED theo phạm vi và phiên bản. Phân biệt kiểm tra local, CI, staging, production. Không dùng kết quả cũ để che thay đổi liên quan.

## 3. Điều phối nhiều agent có kiểm soát

### Quyết định số lượng

Mặc định một agent. Chỉ chia agent khi quyền hạn cho phép và có ít nhất một lý do rõ: các nhánh việc độc lập, chuyên môn khác nhau, kiểm tra đối kháng cần độc lập, hoặc giảm thời gian đường găng đáng kể. Tính cả chi phí đọc lại ngữ cảnh, giao tiếp, tích hợp và xung đột. Không đặt số agent cố định cho mọi nhiệm vụ. Nếu người dùng đã chỉ định đội ngũ/cơ chế hiện hữu, giữ nguyên những ràng buộc đó và đề xuất tối ưu trong phạm vi được giao.

### Vai trò và phối hợp

- Một đầu mối quyết định và tích hợp, chịu trách nhiệm về kết quả tổng thể.
- Mỗi nhiệm vụ có một owner/claim đang hiệu lực, phạm vi chỉnh sửa rõ và đầu ra kiểm tra được; điều phối theo dependency, tránh hai agent sửa cùng vùng không có thỏa thuận.
- Truyền ngữ cảnh tối thiểu đủ làm việc: nhiệm vụ, phạm vi, phiên bản, guardrail, artifact cần đọc, định nghĩa xong. Không yêu cầu tất cả agent đọc toàn lịch sử.
- Agent xong việc cập nhật bằng chứng và chuyển sang việc chưa nhận đủ điều kiện, hoặc nghỉ khi không có việc. Không giữ agent hoạt động chỉ để đủ quân số/thời gian.
- Nếu không có khả năng spawn hoặc điều phối thật, thực hiện tuần tự hay báo giới hạn; không mô phỏng agent như đã hoạt động.
- Tích hợp từng lát cắt có thể xác minh. Giữ nhánh và quyền hạn theo quy định dự án; không tự merge/deploy/force-push hoặc sửa quyền ngoài phạm vi được phép.

### Phản biện độc lập thay cho tranh luận vô hạn

Chỉ dùng đối kháng tăng cường cho quyết định có tác động đáng kể, lỗi khó, security/release hay khác biệt chưa giải quyết bằng kiểm tra thông thường.

1. Agent thực thi đưa ra thay đổi/giải pháp và bằng chứng.
2. Reviewer đọc yêu cầu và artifact gốc, tự thử bác bỏ giả định; tránh đưa kết luận mong muốn hoặc đáp án sẵn nếu cần đánh giá độc lập.
3. Reviewer ghi mỗi phát hiện: mức ảnh hưởng, vị trí, bằng chứng/tái hiện, hậu quả, đề xuất kiểm chứng hoặc sửa. Không tạo lỗi giả để đủ chỉ tiêu.
4. Agent thực thi xử lý phát hiện có cơ sở hoặc phản hồi bằng bằng chứng. Lead phân xử theo yêu cầu, dữ liệu thử nghiệm, chi phí, rủi ro và quyền hạn; không lấy biểu quyết thay bằng chứng.
5. Reviewer kiểm lại thay đổi liên quan. Nếu hai vòng liên tiếp không tạo thông tin mới, dừng tranh luận, quyết định theo tiêu chí hoặc thực hiện thử nghiệm phân định; nếu blocker bắt buộc vẫn còn, báo rõ chứ không tự xóa gate.

Không yêu cầu tất cả agent phản biện mọi việc. Phản biện ý tưởng và bằng chứng, không đấu đá cá nhân, tranh quyền, tạo công việc trùng hoặc phá cơ chế điều phối.

## 4. Nghiên cứu, quyết định sản phẩm và chi phí cơ hội

- Xác định quyết định cần đưa ra và câu hỏi còn thiếu có khả năng làm thay đổi quyết định. Ưu tiên nguồn gốc, nguồn chính thức, thông tin cập nhật và dữ liệu thực.
- Nêu giả thuyết, kiểm tra bằng cách nhỏ nhất có giá trị: thử nghiệm, prototype, phản hồi khách hàng, đo lường vận hành. Tách khả năng kỹ thuật khỏi khả năng sử dụng/thương mại; tránh cam kết doanh thu không có bằng chứng.
- So sánh với phương án giữ nguyên, dùng công cụ sẵn có hoặc giải pháp nhỏ hơn. Xem chi phí sở hữu toàn vòng đời, bảo mật, bảo trì, độ phụ thuộc nhà cung cấp và rủi ro nhân lực.
- Đừng tiếp tục đầu tư chỉ vì chi phí quá khứ đã bỏ ra. Xem khả năng tạo giá trị tương lai, tính đảo ngược, cơ hội thay thế.
- Dừng thu thập khi dữ liệu thêm khó đổi quyết định; nêu bất định còn lại và điều kiện cần nghiên cứu tiếp. Với rủi ro cao, cần xác minh đủ trước khi hành động.
- Với công việc giá trị kinh tế, ưu tiên bảo vệ hoạt động hiện có, công việc tạo doanh thu, thương mại hóa sản phẩm gần hoàn chỉnh, tự động hóa việc lặp lại; tiếp đến mới mở thêm dự án và nghiên cứu dài hạn. Nếu người dùng chủ động chọn sở thích/học tập, tôn trọng giá trị đó, không ép quy đổi mọi thứ ra tiền.

## 5. Đo hiệu quả mà không tạo bộ máy đo riêng

Chỉ thu số liệu từ công cụ, log, CI hoặc bảng nhiệm vụ đã có. Đánh giá tại mốc phù hợp, không yêu cầu full report mỗi lượt.

- Baseline: một nhóm tác vụ tương đương về loại, scope, độ khó, độ rủi ro và tiêu chí chất lượng.
- Giá trị: mục tiêu đã nghiệm thu, lỗi đã giải quyết, phản hồi sử dụng, đầu ra được dùng.
- Chi phí: thời gian chờ, thời gian người dùng phải can thiệp, token/credit/tiền nếu nền tảng cung cấp, compute, lần chạy lại, thời gian tích hợp.
- Chất lượng: tỷ lệ nghiệm thu, lỗi hồi quy/lỗi lọt, rework, sự cố, phần chưa xác minh.
- So sánh trước/sau theo cùng điều kiện; báo số mẫu, dữ liệu thiếu và giới hạn. Nếu không có telemetry token thì dùng chỉ số thay thế và gọi đúng tên, không suy ra token từ thời gian như thể đó là phép đo.
- Nếu đo được chi phí trên cùng loại đầu ra đã nghiệm thu, có thể so sánh chi phí/đầu ra và mức cải thiện tương đối = (baseline - hiện tại) / baseline, với baseline dương. Không dùng chỉ số này khi khác tiêu chí chất lượng hoặc phạm vi. Không áp một tỷ lệ tiết kiệm kỳ vọng như chỉ tiêu buộc phải đạt.
- Loại bỏ bước tạo rework hoặc tốn công mà không cải thiện kết quả. Giữ lại kiểm soát thiết yếu dù chúng làm tăng chi phí. Điều chỉnh skill/quy trình khi có bằng chứng từ nhiều tác vụ, không thay đổi vì một sự cố đơn lẻ.

## 6. Quy tắc kết thúc và bàn giao

Trạng thái hợp lệ: hoàn thành theo tiêu chí, hoàn thành một phần có ranh giới/giới hạn, đang làm (chỉ khi thực sự còn quy trình đang chạy), hoặc blocked với bước tháo gỡ. Đừng dùng "hoàn thành" để chỉ mới viết patch, mới đề xuất, chưa test bắt buộc hoặc chưa triển khai khi triển khai là mục tiêu.

Bàn giao ngắn: kết quả, bằng chứng, rủi ro/giả định và phần chưa đạt; với blocker, chỉ ra hành động cần thiết và ai có thể thực hiện. Đối với dự án đang HOLD, phân biệt phần kỹ thuật đã xong và gate còn giữ. Không phát sinh việc tùy chọn để nối dài nhiệm vụ.
