"""
Detection logic untuk mendeteksi dan menggambar bounding box
"""
from PIL import Image, ImageDraw, ImageFont
from config.settings import DETECTION_COLORS, LABEL_FONT_PATH, LABEL_FONT_SIZE


def draw_detections_on_image(image, results, model, conf_threshold=0.5):
    """
    Gambar bounding box dengan warna pastel dan label hitam
    
    Args:
        image: PIL Image
        results: YOLOv11 detection results
        model: YOLO model instance
        conf_threshold: Confidence threshold untuk filtering
        
    Returns:
        tuple: (image dengan bounding box, statistics dict)
    """
    img_copy = image.copy()
    draw = ImageDraw.Draw(img_copy)
    
    try:
        label_font = ImageFont.truetype(LABEL_FONT_PATH, LABEL_FONT_SIZE)
    except:
        label_font = ImageFont.load_default()
    
    stats = {}
    
    for result in results:
        for box in result.boxes:
            conf = float(box.conf[0])
            
            if conf < conf_threshold:
                continue
            
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]
            
            if cls_name not in stats:
                stats[cls_name] = []
            stats[cls_name].append(conf)
            
            x1, y1, x2, y2 = box.xyxy[0]
            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            
            color = DETECTION_COLORS.get(cls_name, (100, 100, 100))
            
            draw.rectangle([x1, y1, x2, y2], outline=color, width=4)
            
            label = f"{cls_name}\n{conf:.2f}"
            bbox_for_text = draw.textbbox((x1, y1), label, font=label_font)
            text_width = bbox_for_text[2] - bbox_for_text[0]
            text_height = bbox_for_text[3] - bbox_for_text[1]
            
            padding = 10
            draw.rectangle(
                [x1 - padding, y1 - text_height - padding - 15, x1 + text_width + padding, y1],
                fill=color
            )
            
            draw.text(
                (x1, y1 - text_height - 10),
                label,
                fill=(0, 0, 0),
                font=label_font
            )
    
    return img_copy, stats