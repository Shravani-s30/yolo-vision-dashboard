# import streamlit as st
# from ultralytics import YOLO
# import cv2
# import numpy as np
# from PIL import Image
# import tempfile
# import os
# from collections import Counter
# import pandas as pd
# import plotly.express as px

# # ---------------------------
# # LOAD MODEL
# # ---------------------------
# model = YOLO("yolov5s.pt")

# st.title("YOLOv5 Object Detection + Heatmaps + Analytics")

# os.makedirs("outputs", exist_ok=True)

# option = st.sidebar.selectbox(
#     "Choose Mode",
#     ["Image Detection", "Video Detection", "Webcam Detection"]
# )

# # ---------------------------
# # OBJECT COUNT FUNCTION
# # ---------------------------
# def get_object_counts(results, conf_threshold=0.25):

#     boxes = results[0].boxes

#     if boxes is None:
#         return Counter()

#     cls_ids = boxes.cls.cpu().numpy().astype(int)
#     confs = boxes.conf.cpu().numpy()

#     objects = []

#     for cls_id, conf in zip(cls_ids, confs):
#         if conf >= conf_threshold:
#             objects.append(model.names[cls_id])

#     return Counter(objects)


# # ---------------------------
# # CREATE HEATMAP FUNCTION
# # ---------------------------
# def create_heatmap(image, results):

#     heatmap = np.zeros((image.shape[0], image.shape[1]), dtype=np.float32)

#     boxes = results[0].boxes

#     if boxes is not None:

#         xyxy = boxes.xyxy.cpu().numpy()

#         for box in xyxy:
#             x1, y1, x2, y2 = map(int, box)

#             heatmap[y1:y2, x1:x2] += 1

#     # Normalize
#     heatmap = cv2.normalize(heatmap, None, 0, 255, cv2.NORM_MINMAX)
#     heatmap = heatmap.astype(np.uint8)

#     # Apply color map
#     heatmap_color = cv2.applyColorMap(heatmap, cv2.COLORMAP_JET)

#     # Overlay heatmap
#     overlay = cv2.addWeighted(image, 0.6, heatmap_color, 0.4, 0)

#     return overlay


# # ===========================
# # IMAGE DETECTION + COUNTING
# # ===========================
# if option == "Image Detection":

#     uploaded_file = st.file_uploader(
#         "Upload Image",
#         type=["jpg", "jpeg", "png"]
#     )

#     if uploaded_file:

#         image = Image.open(uploaded_file)
#         image_np = np.array(image)

#         # YOLO Detection
#         results = model(image_np)

#         # Annotated image
#         annotated = results[0].plot()

#         # Accurate counts
#         counts = get_object_counts(results)

#         # =====================
#         # SHOW DETECTED IMAGE
#         # =====================
#         st.subheader("Detected Objects")
#         st.image(annotated, channels="BGR")

#         # =====================
#         # OBJECT COUNTS
#         # =====================
#         st.subheader("Object Counts")

#         if len(counts) == 0:
#             st.warning("No objects detected")
#         else:
#             for obj, count in counts.items():
#                 st.write(f"{obj}: {count}")

#         # =====================
#         # ANALYTICS DASHBOARD
#         # =====================
#         if len(counts) > 0:

#             st.subheader("Analytics Dashboard")

#             df = pd.DataFrame({
#                 "Object": list(counts.keys()),
#                 "Count": list(counts.values())
#             })

#             # BAR CHART
#             fig = px.bar(
#                 df,
#                 x="Object",
#                 y="Count",
#                 title="Object Distribution"
#             )

#             st.plotly_chart(fig)

#             # PIE CHART
#             pie_fig = px.pie(
#                 df,
#                 names="Object",
#                 values="Count",
#                 title="Object Percentage"
#             )

#             st.plotly_chart(pie_fig)

#         # =====================
#         # HEATMAP
#         # =====================
#         st.subheader("Detection Heatmap")

#         heatmap_overlay = create_heatmap(image_np, results)

#         st.image(heatmap_overlay, channels="BGR")

#         # =====================
#         # SAVE RESULT
#         # =====================
#         if st.button("Save Result"):

#             save_path = f"outputs/result_{uploaded_file.name}"

#             cv2.imwrite(save_path, annotated)

#             st.success(f"Saved at: {save_path}")

#             with open(save_path, "rb") as file:
#                 st.download_button(
#                     "Download Result",
#                     file,
#                     file_name="detected_image.jpg",
#                     mime="image/jpeg"
#                 )


# # ===========================
# # VIDEO DETECTION
# # ===========================
# elif option == "Video Detection":

#     uploaded_video = st.file_uploader(
#         "Upload Video",
#         type=["mp4", "avi", "mov"]
#     )

#     if uploaded_video:

#         tfile = tempfile.NamedTemporaryFile(delete=False)
#         tfile.write(uploaded_video.read())

#         cap = cv2.VideoCapture(tfile.name)

#         stframe = st.empty()

#         fps = int(cap.get(cv2.CAP_PROP_FPS)) or 20
#         width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)) or 640
#         height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)) or 480

#         output_path = f"outputs/video_{uploaded_video.name}"

#         fourcc = cv2.VideoWriter_fourcc(*'mp4v')

#         out = cv2.VideoWriter(
#             output_path,
#             fourcc,
#             fps,
#             (width, height)
#         )

#         st.info("Processing video...")

#         while cap.isOpened():

#             ret, frame = cap.read()

#             if not ret:
#                 break

#             results = model(frame)

#             annotated = results[0].plot()

#             out.write(annotated)

#             stframe.image(annotated, channels="BGR")

#         cap.release()
#         out.release()

#         st.success(f"Saved video: {output_path}")

#         with open(output_path, "rb") as file:
#             st.download_button(
#                 "Download Video",
#                 file,
#                 file_name="detected_video.mp4",
#                 mime="video/mp4"
#             )


# # ===========================
# # WEBCAM DETECTION
# # ===========================
# elif option == "Webcam Detection":

#     run = st.checkbox("Start Webcam")

#     FRAME_WINDOW = st.image([])

#     cap = cv2.VideoCapture(0)

#     if run:

#         st.info("Webcam running...")

#         while run:

#             ret, frame = cap.read()

#             if not ret:
#                 st.error("Camera not accessible")
#                 break

#             results = model(frame)

#             annotated = results[0].plot()

#             FRAME_WINDOW.image(annotated, channels="BGR")

#     cap.release()

# YOLO Vision Analytics Dashboard (No Confidence Threshold)


import streamlit as st
from ultralytics import YOLO
import cv2
import numpy as np
from PIL import Image
import tempfile
import os
from collections import Counter
import pandas as pd
import plotly.express as px

# =========================================
# PAGE CONFIG
# =========================================
st.set_page_config(
    page_title="YOLO Vision Analytics Dashboard",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================
# CUSTOM CSS (Responsive)
# =========================================
st.markdown("""
<style>

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

[data-testid="stAppViewContainer"]{
    background: linear-gradient(135deg,#0F172A,#111827);
}

[data-testid="stSidebar"]{
    background-color:#111827;
}

.block-container{
    padding-top:1rem;
    padding-bottom:2rem;
}

h1,h2,h3{
    color:white;
}

.stMetric{
    background:#1E293B;
    padding:10px;
    border-radius:12px;
}

.stButton button{
    width:100%;
    border-radius:10px;
    font-weight:bold;
    background:#00E5FF;
    color:black;
}

.stTabs [data-baseweb="tab-list"]{
    gap:10px;
    overflow-x:auto;
}

.stTabs [data-baseweb="tab"]{
    white-space:nowrap;
}

@media (max-width:768px){

    h1{
        font-size:28px !important;
    }

    p{
        font-size:14px !important;
    }

    .block-container{
        padding-left:1rem;
        padding-right:1rem;
    }
}

</style>
""", unsafe_allow_html=True)

# =========================================
# LOAD MODEL
# =========================================
@st.cache_resource
def load_model():
    return YOLO("yolov5s.pt")

model = load_model()

# =========================================
# HEADER
# =========================================
st.markdown("""
<h1 style='text-align:center;'>
🎯 YOLO Vision Analytics Dashboard
</h1>

<p style='text-align:center;color:lightgray;'>
Object Detection • Counting • Heatmaps • Analytics
</p>
""", unsafe_allow_html=True)

# =========================================
# SIDEBAR
# =========================================
st.sidebar.title("⚙️ Navigation")

option = st.sidebar.radio(
    "Select Mode",
    [
        "Image Detection",
        "Video Detection",
        "Webcam Detection"
    ]
)


os.makedirs("outputs", exist_ok=True)

# =========================================
# OBJECT COUNT
# =========================================
def get_object_counts(results):

    boxes = results[0].boxes

    if boxes is None:
        return Counter()

    cls_ids = boxes.cls.cpu().numpy().astype(int)

    detected_objects = [
        model.names[cls_id]
        for cls_id in cls_ids
    ]

    return Counter(detected_objects)

# =========================================
# HEATMAP
# =========================================
def create_heatmap(image, results):

    heatmap = np.zeros(
        (image.shape[0], image.shape[1]),
        dtype=np.float32
    )

    boxes = results[0].boxes

    if boxes is not None:

        xyxy = boxes.xyxy.cpu().numpy()

        for box in xyxy:

            x1, y1, x2, y2 = map(int, box)

            heatmap[y1:y2, x1:x2] += 1

    heatmap = cv2.normalize(
        heatmap,
        None,
        0,
        255,
        cv2.NORM_MINMAX
    )

    heatmap = heatmap.astype(np.uint8)

    heatmap_color = cv2.applyColorMap(
        heatmap,
        cv2.COLORMAP_JET
    )

    overlay = cv2.addWeighted(
        image,
        0.6,
        heatmap_color,
        0.4,
        0
    )

    return overlay

# =========================================
# IMAGE DETECTION
# =========================================
if option == "Image Detection":

    uploaded_file = st.file_uploader(
        "📷 Upload Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:

        image = Image.open(uploaded_file).convert("RGB")
        image_np = np.array(image)

        results = model(image_np)

        annotated = results[0].plot()

        counts = get_object_counts(results)

        tab1, tab2, tab3, tab4 = st.tabs(
            [
                "🎯 Detection",
                "📊 Analytics",
                "🔥 Heatmap",
                "📋 Detection Table"
            ]
        )

        # =================================
        # DETECTION TAB
        # =================================
        with tab1:

            st.image(
                annotated,
                use_container_width=True,
                channels="BGR"
            )

            total_objects = sum(counts.values())
            unique_objects = len(counts)

            st.metric(
                "🎯 Total Objects",
                total_objects
            )

            st.metric(
                "📦 Classes Detected",
                unique_objects
            )

            st.subheader("Detected Object Counts")

            if len(counts) == 0:
                st.warning("No objects detected")
            else:
                count_df = pd.DataFrame({
                    "Object": list(counts.keys()),
                    "Count": list(counts.values())
                })

                st.dataframe(
                    count_df,
                    use_container_width=True
                )

        # =================================
        # ANALYTICS TAB
        # =================================
        with tab2:

            if len(counts) > 0:

                analytics_df = pd.DataFrame({
                    "Object": list(counts.keys()),
                    "Count": list(counts.values())
                })

                bar_fig = px.bar(
                    analytics_df,
                    x="Object",
                    y="Count",
                    title="Object Distribution"
                )

                st.plotly_chart(
                    bar_fig,
                    use_container_width=True
                )

                pie_fig = px.pie(
                    analytics_df,
                    names="Object",
                    values="Count",
                    title="Object Percentage"
                )

                st.plotly_chart(
                    pie_fig,
                    use_container_width=True
                )

        # =================================
        # HEATMAP TAB
        # =================================
        with tab3:

            heatmap = create_heatmap(
                image_np,
                results
            )

            st.image(
                heatmap,
                use_container_width=True,
                channels="BGR"
            )

        # =================================
        # DETECTION TABLE TAB
        # =================================
        with tab4:

            boxes = results[0].boxes

            if boxes is not None:

                cls_ids = boxes.cls.cpu().numpy().astype(int)

                detection_data = []

                for cls_id in cls_ids:

                    detection_data.append({
                        "Detected Object":
                        model.names[cls_id]
                    })

                detect_df = pd.DataFrame(
                    detection_data
                )

                st.dataframe(
                    detect_df,
                    use_container_width=True
                )

        st.divider()

        if st.button("💾 Save Result"):

            save_path = (
                f"outputs/result_{uploaded_file.name}"
            )

            cv2.imwrite(
                save_path,
                annotated
            )

            st.success(
                f"Saved Successfully: {save_path}"
            )

            with open(save_path, "rb") as file:

                st.download_button(
                    "⬇ Download Result",
                    file,
                    file_name="detected_image.jpg",
                    mime="image/jpeg"
                )

# =========================================
# VIDEO DETECTION
# =========================================
elif option == "Video Detection":

    uploaded_video = st.file_uploader(
        "🎥 Upload Video",
        type=["mp4", "avi", "mov"]
    )

    if uploaded_video:

        tfile = tempfile.NamedTemporaryFile(
            delete=False
        )

        tfile.write(
            uploaded_video.read()
        )

        cap = cv2.VideoCapture(
            tfile.name
        )

        stframe = st.empty()

        st.info("Processing Video...")

        while cap.isOpened():

            ret, frame = cap.read()

            if not ret:
                break

            results = model(frame)

            annotated = results[0].plot()

            stframe.image(
                annotated,
                channels="BGR",
                use_container_width=True
            )

        cap.release()

        st.success(
            "✅ Video Processing Complete"
        )

# =========================================
# WEBCAM DETECTION
# =========================================
elif option == "Webcam Detection":

    run = st.checkbox(
        "📹 Start Webcam"
    )

    frame_window = st.image([])

    cap = cv2.VideoCapture(0)

    while run:

        ret, frame = cap.read()

        if not ret:

            st.error(
                "❌ Camera Not Found"
            )

            break

        results = model(frame)

        annotated = results[0].plot()

        frame_window.image(
            annotated,
            channels="BGR",
            use_container_width=True
        )

    cap.release()
