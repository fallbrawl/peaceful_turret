from PIL import Image, ImageDraw
from turret_controls import TurretControls
from display_hud import DisplayHUD
from vision_processor import VisionProcessor

def main():
    turret = TurretControls()
    hud = DisplayHUD()
    vision = VisionProcessor()
    frame_count = 0

    try:
        while True:
            frame = vision.get_frame()
            results = vision.detect_face(frame)
            
            pil_img = Image.fromarray(frame)
            draw = ImageDraw.Draw(pil_img)

            if results.detections:
                bbox = results.detections[0].location_data.relative_bounding_box
                x, y, w, h = int(bbox.xmin*320), int(bbox.ymin*240), int(bbox.width*320), int(bbox.height*240)
                draw.rectangle([x, y, x+w, y+h], outline="lime", width=3)
                
                face_center_x = bbox.xmin + (bbox.width / 2)
                turret.update_position(face_center_x - 0.5)

            frame_count += 1
            if frame_count % 10 == 0:
                hud.push_frame(pil_img)
                frame_count = 0

    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        vision.picam2.stop()

if __name__ == "__main__":
    main()