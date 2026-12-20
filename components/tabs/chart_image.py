import streamlit as st
from utils.helpers import chart_loader
from utils.pipelines.local_files_pipeline import charts_pipeline
import os
from tempfile import NamedTemporaryFile
import utils.logs as logs

def chart_image():
    chart_image_files = st.file_uploader('Upload your chart image here', type=['png', 'jpg', 'jpeg', 'svg'], accept_multiple_files=True)
    chart_image_paths = []

    if chart_image_files:
        for chart_image_file in chart_image_files:
            # Create a NamedTemporaryFile and write the image data to it
            with NamedTemporaryFile(delete=False) as temp_file:
                temp_file.write(chart_image_file.getbuffer())
                chart_image_paths.append(temp_file.name)

        # Display the images in the chat
        st.image(chart_image_paths, use_column_width=True)

        if chart_image_paths:
            st.session_state['images_list'] = chart_image_paths

            with st.spinner('Processing...'):
                logs.log.info('running the charts_pipeline')
                charts_responses = chart_loader(chart_image_paths, 'summarize this chart and give detailed description')
                charts_pipeline(charts_responses)