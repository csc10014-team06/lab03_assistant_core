# Lab 6 — H2 reflection (dieu_sp)

Explain RAG to a friend who never studied AI, using the picture of an open-book exam. Mention at least one
thing **our code** checks that the model does not (e.g. the grounding check, or the `min_score` threshold).
Exactly 5 lines between the markers, in your own words (English or Vietnamese). Do not copy a teammate.

<!-- reflection:start -->
RAG giống như đi thi được mở sách: trước khi viết câu trả lời, mình lật đúng trang trong sổ tay sinh viên rồi mới trả lời.
Bước "lật sách" là retrieval: code tìm 3 đoạn khớp với câu hỏi nhất, rồi đưa cho model như trang sách đang mở trên bàn.
Model chỉ được viết dựa trên các đoạn đó và phải ghi rõ đã lấy từ đoạn nào, giống ghi số trang khi trích dẫn.
Nếu đoạn khớp nhất vẫn thấp hơn min_score thì code bắt trả lời "I don't know", vì sách không có câu đó mà đoán bừa thì dễ sai.
Grounding check là do code kiểm, không phải model: nếu model trích một đoạn không có trong các trang đã mở thì câu trả lời bị loại.
<!-- reflection:end -->
