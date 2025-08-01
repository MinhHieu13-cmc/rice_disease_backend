from rest_framework.decorators import api_view, parser_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from PIL import Image
from .ml_model.predictor import du_doan_benh_tu_anh_pil
from api.models import BenhLua, PredictionHistory
from rest_framework.parsers import MultiPartParser
import cloudinary.uploader
import traceback
from cloudinary.uploader import upload
from io import BytesIO
@api_view(['POST'])
@parser_classes([MultiPartParser])
@permission_classes([IsAuthenticated])
def du_doan_anh(request):
    try:
        image_file = request.FILES.get("image")
        if not image_file:
            return Response({"error": "Thiếu ảnh"}, status=400)

        # Đọc nội dung file ảnh vào bộ nhớ
        image_data = image_file.read()
        image_stream = BytesIO(image_data)

        # ✅ Upload lần đầu lên Cloudinary (nếu cần)
        try:
            upload_result = upload(BytesIO(image_data))  # dùng BytesIO để không thay đổi pointer gốc
            print("✅ Upload Cloudinary thành công:", upload_result['secure_url'])
        except Exception as e:
            print("❌ Upload Cloudinary lỗi:", e)

        print("📷 Nhận ảnh:", image_file.name, "Loại:", image_file.content_type, "Size:", image_file.size)

        # ✅ Xử lý ảnh
        try:
            image = Image.open(BytesIO(image_data)).convert("RGB")
        except Exception as e:
            print("❌ Không đọc được ảnh:", e)
            return Response({"error": "Ảnh không hợp lệ hoặc bị hỏng"}, status=400)

        # ✅ Dự đoán
        kq = du_doan_benh_tu_anh_pil(image)
        if "message" in kq:
            return Response({"message": kq["message"]}, status=200)

        # ✅ Lấy thông tin bệnh
        thong_tin = BenhLua.objects.filter(ten_benh__iexact=kq["ten_benh"]).first()
        kq["mo_ta"] = thong_tin.mo_ta if thong_tin else "Chưa có mô tả"
        kq["giai_phap"] = thong_tin.giai_phap if thong_tin else "Chưa có giải pháp"

        # ✅ Upload lần chính thức lên Cloudinary
        try:
            cloudinary_response = cloudinary.uploader.upload(
                BytesIO(image_data),  # dùng lại dữ liệu
                folder="predictions",
                resource_type="image"
            )
        except Exception as e:
            print("❌ Upload Cloudinary lỗi:", e)
            return Response({"error": "Không upload được ảnh lên Cloudinary"}, status=500)

        # ✅ Lưu lịch sử
        try:
            prediction = PredictionHistory.objects.create(
                user=request.user,
                image=cloudinary_response['public_id'],
                disease_name=kq["ten_benh"],
                disease_name_en=kq["ten_benh_en"],
                confidence=kq["do_tin_cay"],
                description=kq["mo_ta"],
                solution=kq["giai_phap"]
            )
        except Exception as e:
            print("❌ Lưu lịch sử lỗi:", e)
            return Response({"error": "Không lưu được lịch sử dự đoán"}, status=500)

        return Response({
            "label": kq["ten_benh"],
            "confidence": kq["do_tin_cay"],
            "mo_ta": kq["mo_ta"],
            "giai_phap": kq["giai_phap"],
            "image_url": cloudinary_response['secure_url'],
            "prediction_id": prediction.id,
            "prediction_created_at": prediction.created_at
        })

    except Exception as e:
        print("❌ Lỗi tổng quát:", str(e))
        print(traceback.format_exc())
        return Response({"error": "Lỗi server: " + str(e)}, status=500)
