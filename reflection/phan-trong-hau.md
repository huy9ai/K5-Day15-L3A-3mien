# Reflection — Phan Trọng Hậu

1. **Vai trò và phần mình làm**\
   Tôi phụ trách bằng chứng về vướng mắc của học viên, bộ câu thử và hồ sơ đánh giá trợ giảng pre-class.\
   Tôi dùng log BTC để xác định tình huống cần kiểm tra, trong đó 100/1.108 lượt hỏi dưới video bị gắn cờ thiếu ngữ cảnh. Xem [tổng hợp bằng chứng](../evidence/summary.md).\
   Tôi phụ trách mở rộng [benchmark](../eval/benchmark.csv) từ 12 lên 21 câu và ghi nhận kết quả trên cùng bộ câu. [Báo cáo](../eval/report.md) ghi lượt 1 đạt 15/21 và lượt 2 đạt 19/21.

2. **AI hỗ trợ mình thế nào**\
   Tôi dùng Codex để soạn câu thử từ các tình huống ghi trong log, chạy và chấm lượt 1, rồi trích ba lỗi cụ thể vào báo cáo.\
   Tôi yêu cầu cập nhật bản metric ban đầu thành bốn metric theo chuẩn Huy chốt ở CP2. Xem [metric spec](../eval/metric_spec.yaml).\
   Các câu tái dựng ghi rõ mã lượt và tín hiệu quan sát được. Câu chữ do nhóm soạn vì log chỉ lưu hành vi và độ dài câu hỏi.

3. **Một câu thử trượt và bài học**\
   Ở câu B19, học viên hỏi vì sao cần hiểu vấn đề trước khi chọn model và xin mốc để xem lại. Xem [ví dụ trong báo cáo](../eval/report.md#ba-lỗi-cụ-thể-trong-lượt-1).\
   Câu trả lời lượt 1 dẫn đúng mã `D02-S01` nhưng ghi cả `03:48` và `03:47`. Mốc trong [kho bài](../data/lessons.json) là `03:48`.\
   Tôi rút ra rằng khi chấm trích dẫn, cần đối chiếu từng mã, mốc xem và nội dung được dẫn. Kiểm tra mã có tồn tại chỉ là bước đầu.
