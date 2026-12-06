# Thiết lập trang Admin (Firebase)

Trang `admin.html` dùng **Firebase** (dịch vụ của Google) để lưu bài nào đang mở cho học sinh. Gói miễn phí (Spark) là đủ dùng, không cần thẻ thanh toán.

Trong lúc chưa thiết lập, trang web vẫn chạy như cũ: mọi bài đã soạn đều mở, còn trang admin chỉ hiện hướng dẫn.

## 1. Tạo project

1. Vào <https://console.firebase.google.com>, đăng nhập Google, bấm **Create a project** (Tạo dự án).
2. Đặt tên, ví dụ `foundation-course`. Google Analytics không cần, có thể tắt.

## 2. Thêm Web app và lấy cấu hình

1. Trong project, bấm biểu tượng **Web** (`</>`), đặt tên app (ví dụ `site`). **Không** cần tick Firebase Hosting.
2. Firebase hiện một đoạn `const firebaseConfig = { apiKey: "...", authDomain: "...", projectId: "...", ... }`.
3. Mở `assets/firebase-config.js` trong repo và thay dòng `export const firebaseConfig = null;` bằng:

   ```js
   export const firebaseConfig = {
     apiKey: "...",
     authDomain: "...",
     projectId: "...",
     storageBucket: "...",
     messagingSenderId: "...",
     appId: "..."
   };
   ```

   Các giá trị này **không phải bí mật**: Firebase thiết kế để chúng nằm công khai trong trang web. Quyền đọc/ghi được kiểm soát bằng rules ở bước 4. Thầy cũng có thể gửi đoạn này cho Claude để dán giúp.

## 3. Bật đăng nhập và tạo tài khoản admin

1. Menu **Build → Authentication → Get started**.
2. Tab **Sign-in method** → chọn **Email/Password** → bật **Enable** (dòng đầu tiên) → **Save**.
3. Tab **Users** → **Add user**: nhập email và mật khẩu thầy sẽ dùng để vào trang admin.
4. Tab **Settings → Authorized domains**: kiểm tra đã có `thanh990522.github.io`. Nếu chưa có thì bấm **Add domain** để thêm.

## 4. Tạo Firestore và dán rules

1. Menu **Build → Firestore Database → Create database**.
2. Chọn location gần Việt Nam, ví dụ `asia-southeast1 (Singapore)`. Lưu ý: location không đổi được sau khi tạo.
3. Chọn **Start in production mode**.
4. Tab **Rules**: xóa nội dung cũ, dán toàn bộ nội dung file `firebase/firestore.rules` trong repo, rồi bấm **Publish**.

## 5. Cấp quyền admin cho tài khoản

1. Commit file `assets/firebase-config.js` đã sửa lên `main` và đợi khoảng 1 phút để GitHub Pages cập nhật.
2. Mở `https://thanh990522.github.io/foundation-course/admin.html` và đăng nhập bằng tài khoản ở bước 3.
3. Trang sẽ báo **"Tài khoản chưa có quyền admin"** và hiện **UID** của tài khoản. Bấm **Sao chép**.
4. Quay lại Firebase console → **Firestore Database → Data** → **Start collection**:
   - Collection ID: `admins`
   - Document ID: dán UID vừa sao chép
   - Không cần thêm field nào. Nếu console bắt buộc phải có field thì thêm `name` (string) với tên thầy.
   - Bấm **Save**.
5. Tải lại trang admin. Từ giờ thầy có thể đóng/mở bài.

Muốn thêm admin khác thì lặp lại bước 3 (Add user) và bước 5 với tài khoản mới.

## Cách hoạt động

| Tình huống | Học sinh thấy |
|---|---|
| Chưa thiết lập Firebase | Mọi bài đã soạn đều mở (như trước đây) |
| Đã thiết lập, chưa bấm lưu lần nào | Mọi bài đã soạn đều mở |
| Thầy đã đóng/mở bài | Chỉ những bài thầy bật **Mở** |
| Soạn thêm bài mới (L15, L16…) hoặc bài ôn tập mới | Bài mới **đóng** cho tới khi thầy bật trong admin |
| Không tải được Firebase (mất mạng) | Bài bị chặn, có nút **Thử lại** |

- Trên trang chủ, bài đang đóng hiện **🔒 Chưa mở** và không bấm vào được.
- Mở trực tiếp link bài đang đóng thì học sinh thấy màn hình **"Bài học chưa mở"**.
- Thầy (đã đăng nhập admin trên trình duyệt đó) vẫn xem được bài đang đóng, kèm dải cảnh báo ở đầu trang.
- Mở file bài học trực tiếp trên máy (`file://`, không qua web) thì không kiểm tra khóa, để thầy dùng offline khi dạy.

**Giới hạn:** repo đang để public và trang chạy trên GitHub Pages (web tĩnh), nên khóa bài chỉ chặn ở giao diện. Người rành kỹ thuật vẫn đọc được mã nguồn bài học trên GitHub. Muốn khóa tuyệt đối thì phải chuyển nội dung bài học lên máy chủ có kiểm tra đăng nhập.

## Kiểm tra rules trên máy (tùy chọn, dành cho dev)

```bash
cd firebase && npx firebase-tools emulators:start --only auth,firestore --project demo-foundation
```

Khi chạy với emulator, đặt `emulator` trong `assets/firebase-config.js` thành `{ host: "127.0.0.1", firestorePort: 8080, authPort: 9099 }`.
