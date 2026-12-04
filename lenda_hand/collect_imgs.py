# import os
# import cv2
# data_dir='./data'
# if not os.path.exists(data_dir):
#     os.makedirs(data_dir)

# number_of_classes=37
# dataset_size=200
# cap=cv2.VideoCapture(0)
# for i in range(number_of_classes):
#     if not os.path.exists(data_dir+'/'+str(i)):
#         os.makedirs(data_dir+'/'+str(i))

#     print('Collecting images for class:',i)
#     done=False
#     cap.set(cv2.CAP_PROP_BRIGHTNESS, 150)    # Set brightness (if supported)
#     cap.set(cv2.CAP_PROP_CONTRAST, 50) 
#     while True:
#         ret,frame=cap.read()
#         flipped_frame = cv2.flip(frame, 1)
#         cv2.putText(frame,'If you ready Press"Q" for Collecting images for class:'+str(i),(100,50),cv2.FONT_HERSHEY_SIMPLEX,1.3,(0,255,0),3,cv2.LINE_AA)
#         cv2.imshow('Collecting images',frame)
#         if cv2.waitKey(1) == ord('q'):
#             break
#     counter=0
#     while counter<dataset_size:
#         ret,frame=cap.read()
#         cv2.imshow('Collecting images',frame)
#         cv2.waitKey(1)
#         cv2.imwrite(data_dir+'/'+str(i)+'/'+str(counter)+'.jpg',frame)
#         counter+=1
# cap.release()
# cv2.destroyAllWindows()




import os
import cv2

# Directory to store the collected images
data_dir = './data'
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

# Number of classes and dataset size per class
number_of_classes = 37
dataset_size = 200

# Initialize the camera
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Unable to access the camera.")
    exit()

# Adjust camera properties
cap.set(cv2.CAP_PROP_BRIGHTNESS, 150)  # Adjust brightness (if supported)
cap.set(cv2.CAP_PROP_CONTRAST, 50)     # Adjust contrast (if supported)

# Loop through each class
for i in range(36,37):
    class_dir = os.path.join(data_dir, str(i))
    if not os.path.exists(class_dir):
        os.makedirs(class_dir)

    print('Collecting images for class:', i)

    # Display a message to prepare for image collection
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Unable to read frame.")
            break
        
        # Flip the frame horizontally
        flipped_frame = cv2.flip(frame, 1)
        
        # Show preparation message
        cv2.putText(flipped_frame, 
                    f'If ready, press "Q" to collect images for class: {i}', 
                    (50, 50), 
                    cv2.FONT_HERSHEY_SIMPLEX, 
                    1, 
                    (0, 255, 0), 
                    2, 
                    cv2.LINE_AA)
        
        cv2.imshow('Collecting images', flipped_frame)
        
        # Wait for 'Q' to start collecting images
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Start collecting images
    counter = 0
    while counter < dataset_size:
        ret, frame = cap.read()
        if not ret:
            print("Error: Unable to read frame.")
            break
        
        # Flip the frame horizontally
        flipped_frame = cv2.flip(frame, 1)
        
        # Display the flipped frame
        cv2.imshow('Collecting images', flipped_frame)
        
        # Save the flipped frame
        cv2.imwrite(os.path.join(class_dir, f'{counter}.jpg'), flipped_frame)
        counter += 1

        # Exit collection early if 'Q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Exiting early for class:", i)
            break

# Release resources
cap.release()
cv2.destroyAllWindows()
