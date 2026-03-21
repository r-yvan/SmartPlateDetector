import cv2
import os
import csv
import time
from datetime import datetime

from src.camera import Camera
from src.detect import Detector
from src.align import Aligner
from src.ocr import OCR
from src.validate import Validator
from src.temporal import TemporalFilter

def main():
    # 1. Initialize Components
    cam = Camera(0)  # Use 0 for live webcam
    detector = Detector()
    aligner = Aligner()
    ocr = OCR()
    validator = Validator()
    temporal = TemporalFilter(buffer_size=5)

    csv_file = os.path.join("data", "plates.csv")
    if not os.path.exists(csv_file):
        with open(csv_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Plate", "Timestamp"])

    last_saved_plate = ""
    last_saved_time = 0
    COOLDOWN = 10  # Seconds between saving the same plate

    print("Pipeline running... Press 'q' to quit.")

    while True:
        ret, frame = cam.get_frame()
        if not ret:
            print("Failed to grab frame.")
            break

        # Step 1: Detection
        plates = detector.detect(frame)

        if len(plates) > 0:
            print(f"[DEBUG] {len(plates)} potential plate(s) detected.")

        for box in plates:
            x, y, w, h = box
            plate_img = detector.crop_plate(frame, box)

            # Step 2: Alignment (Preprocessing)
            aligned_plate = aligner.align(plate_img)

            # Step 3: OCR
            raw_text = ocr.extract_text(aligned_plate)
            refined_text = ocr.refine_text(raw_text)
            
            if refined_text:
                print(f"[DEBUG] OCR Raw: '{raw_text.strip()}' -> Refined: '{refined_text}'")

            # Step 4: Validation (Regex)
            valid, plate_text = validator.validate(refined_text)

            if valid:
                print(f"[DEBUG] VALID plate detected: {plate_text}")
                # Step 5: Temporal Filtering
                temporal.add_candidate(plate_text)
                confirmed_plate = temporal.get_confirmed_plate()

                if confirmed_plate:
                    print(f"[DEBUG] CONFIRMED plate: {confirmed_plate}")
                    # Draw on frame
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(frame, f"Confirmed: {confirmed_plate}", (x, y - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

                    # Step 6: Save
                    now = time.time()
                    if confirmed_plate != last_saved_plate or (now - last_saved_time) > COOLDOWN:
                        with open(csv_file, "a", newline="") as f:
                            writer = csv.writer(f)
                            writer.writerow([confirmed_plate, datetime.now().strftime("%Y-%m-%d %H:%M:%S")])
                        print(f"SAVED: {confirmed_plate}")
                        last_saved_plate = confirmed_plate
                        last_saved_time = now
            else:
                if refined_text:
                    print(f"[DEBUG] Invalid plate format: {refined_text}")


            # Provide feedback on the original frame
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

        cv2.imshow("Number Plate Extraction Pipeline", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
