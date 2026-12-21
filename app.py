"""Streamlit prototype: Early warning prediction for student dropout.

The model predicts one of three outcomes: Dropout, Enrolled, or Graduate.
This deployment uses enrollment-time features only.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "outputs" / "best_dropout_pipeline.joblib"
METADATA_PATH = BASE_DIR / "feature_metadata.json"

st.set_page_config(
    page_title="Jaya Jaya Institut | Student Dropout Prediction",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)


@st.cache_resource(show_spinner="Memuat model Machine Learning...")
def load_assets() -> tuple[Any, dict[str, Any]]:
    """Load trusted model artifact and feature metadata once per app process."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model tidak ditemukan di {MODEL_PATH}. Pastikan folder outputs ikut diunggah."
        )
    if not METADATA_PATH.exists():
        raise FileNotFoundError(
            f"Metadata fitur tidak ditemukan di {METADATA_PATH}. Pastikan feature_metadata.json tersedia."
        )
    model = joblib.load(MODEL_PATH)
    metadata = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    return model, metadata


def decision_threshold(metadata: dict[str, Any]) -> float:
    """Ambang keputusan operasional untuk kelas Dropout (default 0,50 jika tidak tersedia)."""
    threshold_config = metadata.get("decision_threshold", {})
    return float(threshold_config.get("value", 0.5))


def predict_with_threshold(
    model: Any, input_frame: pd.DataFrame, metadata: dict[str, Any]
) -> tuple[np.ndarray, np.ndarray]:
    """Prediksi dengan ambang keputusan kustom pada kelas Dropout.

    Jika probabilitas Dropout >= ambang, prediksi = Dropout.
    Sebaliknya, pilih kelas dengan probabilitas tertinggi di antara Enrolled dan Graduate.
    """
    probabilities = model.predict_proba(input_frame)
    classes = [str(label) for label in model.classes_]
    threshold = decision_threshold(metadata)

    dropout_index = classes.index("Dropout")
    dropout_probability = probabilities[:, dropout_index]

    predictions: list[str] = []
    non_dropout_indices = [i for i in range(len(classes)) if classes[i] != "Dropout"]
    for index, prob in enumerate(dropout_probability):
        if prob >= threshold:
            predictions.append("Dropout")
        else:
            best = max(non_dropout_indices, key=lambda i: probabilities[index, i])
            predictions.append(classes[best])

    return np.array(predictions), probabilities


def format_code(feature: str, value: int | float, metadata: dict[str, Any]) -> str:
    """Show a human-readable label while retaining the numeric category code."""
    key = str(int(value)) if float(value).is_integer() else str(value)
    label = metadata.get("category_labels", {}).get(feature, {}).get(key)
    if label:
        return f"{label} (kode {key})"
    return f"Kode {key}"


def default_row(metadata: dict[str, Any]) -> pd.DataFrame:
    """Create one valid sample row for the CSV template download."""
    row: dict[str, Any] = {}
    for feature in metadata["categorical_features"]:
        row[feature] = metadata["categorical_modes"][feature]
    for feature in metadata["numeric_features"]:
        stats = metadata["numeric_stats"][feature]
        value = stats["median"]
        row[feature] = int(round(value)) if stats["is_integer"] else float(value)
    return pd.DataFrame([row], columns=metadata["features"])


def parse_uploaded_csv(uploaded_file: Any) -> pd.DataFrame:
    """Read a CSV using delimiter inference, with comma and semicolon fallback."""
    raw = uploaded_file.getvalue()
    from io import BytesIO

    try:
        frame = pd.read_csv(BytesIO(raw), sep=None, engine="python")
        if frame.shape[1] == 1 and ";" in raw[:500].decode("utf-8-sig", errors="ignore"):
            frame = pd.read_csv(BytesIO(raw), sep=";")
    except Exception:
        frame = pd.read_csv(BytesIO(raw), sep=";")
    frame.columns = frame.columns.astype(str).str.strip()
    return frame


def prepare_input_frame(
    source: pd.DataFrame, metadata: dict[str, Any]
) -> tuple[pd.DataFrame | None, list[str], list[str]]:
    """Validate and convert uploaded fields into the model's expected schema."""
    required = metadata["features"]
    missing = [col for col in required if col not in source.columns]
    if missing:
        return None, missing, []

    model_input = source[required].copy()
    errors: list[str] = []
    warnings_list: list[str] = []

    # All model inputs in this dataset are numeric values or numeric category codes.
    for column in required:
        original = model_input[column]
        converted = pd.to_numeric(original, errors="coerce")
        invalid = original.notna() & original.astype(str).str.strip().ne("") & converted.isna()
        if invalid.any():
            examples = original[invalid].astype(str).head(3).tolist()
            errors.append(
                f"Kolom '{column}' berisi nilai nonnumerik (contoh: {examples}). Gunakan kode/nilai numerik sesuai template."
            )
        model_input[column] = converted

    for column in metadata["categorical_features"]:
        valid_values = set(metadata["categorical_options"].get(column, []))
        supplied = set(model_input[column].dropna().tolist())
        unknown = sorted(supplied - valid_values)
        if unknown:
            warnings_list.append(
                f"Kolom '{column}' memiliki kode yang tidak ditemukan pada data pelatihan: {unknown[:5]}. Model akan menangani kategori yang tidak dikenal tanpa menghentikan prediksi."
            )

    return model_input, [], errors + warnings_list


def show_prediction(prediction: str, probabilities: np.ndarray, classes: list[str]) -> None:
    """Render one student's predicted class and class probabilities."""
    probability_map = {str(label): float(prob) for label, prob in zip(classes, probabilities)}
    dropout_probability = probability_map.get("Dropout", 0.0)

    if prediction == "Dropout":
        st.error("**Hasil prediksi: Dropout** — mahasiswa perlu ditinjau lebih lanjut oleh tim pendamping.")
    elif prediction == "Enrolled":
        st.info("**Hasil prediksi: Enrolled** — model memperkirakan mahasiswa masih berstatus enrolled.")
    else:
        st.success("**Hasil prediksi: Graduate** — model memperkirakan mahasiswa akan menyelesaikan pendidikan.")

    metric_cols = st.columns(2)
    metric_cols[0].metric("Status prediksi", prediction)
    metric_cols[1].metric("Probabilitas Dropout", f"{dropout_probability:.1%}")

    probability_frame = pd.DataFrame(
        {"Probabilitas": [probability_map.get(label, 0.0) for label in classes]},
        index=classes,
    )
    st.markdown("**Probabilitas setiap kelas**")
    st.bar_chart(probability_frame)
    st.dataframe(
        pd.DataFrame({"Status": classes, "Probabilitas": [probability_map.get(label, 0.0) for label in classes]}),
        hide_index=True,
        use_container_width=True,
        column_config={"Probabilitas": st.column_config.ProgressColumn("Probabilitas", min_value=0.0, max_value=1.0, format="%.1%%")},
    )


def render_manual_prediction(model: Any, metadata: dict[str, Any]) -> None:
    st.subheader("Prediksi satu mahasiswa")
    st.write(
        "Isi data mahasiswa yang diketahui pada saat pendaftaran. Semua kategori berbentuk kode sesuai dataset pelatihan."
    )

    categorical_groups = [
        ("Identitas dan kondisi mahasiswa", [
            "Marital_status", "Gender", "Age_at_enrollment", "International",
            "Displaced", "Educational_special_needs",
        ]),
        ("Informasi pendaftaran dan pendidikan", [
            "Application_mode", "Application_order", "Course", "Daytime_evening_attendance",
            "Previous_qualification", "Previous_qualification_grade", "Admission_grade",
        ]),
        ("Latar belakang keluarga", [
            "Nacionality", "Mothers_qualification", "Fathers_qualification",
            "Mothers_occupation", "Fathers_occupation",
        ]),
        ("Kondisi finansial", [
            "Debtor", "Tuition_fees_up_to_date", "Scholarship_holder",
        ]),
        ("Indikator ekonomi", ["Unemployment_rate", "Inflation_rate", "GDP"]),
    ]

    labels = metadata.get("labels", {})
    values: dict[str, Any] = {}

    with st.form("manual_student_prediction"):
        for section_title, group_features in categorical_groups:
            selected_features = [f for f in group_features if f in metadata["features"]]
            if not selected_features:
                continue
            st.markdown(f"##### {section_title}")
            cols = st.columns(2)
            for index, feature in enumerate(selected_features):
                with cols[index % 2]:
                    if feature in metadata["categorical_features"]:
                        options = metadata["categorical_options"][feature]
                        default_value = metadata["categorical_modes"][feature]
                        default_index = options.index(default_value) if default_value in options else 0
                        values[feature] = st.selectbox(
                            labels.get(feature, feature),
                            options=options,
                            index=default_index,
                            format_func=lambda value, f=feature: format_code(f, value, metadata),
                            key=f"manual_{feature}",
                        )
                    else:
                        stats = metadata["numeric_stats"][feature]
                        is_integer = stats["is_integer"]
                        minimum = int(np.floor(stats["min"])) if is_integer else float(stats["min"])
                        maximum = int(np.ceil(stats["max"])) if is_integer else float(stats["max"])
                        default = int(round(stats["median"])) if is_integer else float(stats["median"])
                        values[feature] = st.number_input(
                            labels.get(feature, feature),
                            min_value=minimum,
                            max_value=maximum,
                            value=default,
                            step=1 if is_integer else 0.1,
                            format="%d" if is_integer else "%.2f",
                            key=f"manual_{feature}",
                        )

        submitted = st.form_submit_button("Prediksi status mahasiswa", type="primary", use_container_width=True)

    if submitted:
        input_frame = pd.DataFrame([values], columns=metadata["features"])
        prediction, probabilities = predict_with_threshold(model, input_frame, metadata)
        prediction = str(prediction[0])
        probabilities = probabilities[0]
        st.divider()
        show_prediction(prediction, probabilities, list(model.classes_))
        st.caption(
            "Probabilitas merupakan keluaran model, bukan kepastian hasil studi. Gunakan sebagai sinyal awal untuk pemeriksaan dan pendampingan, bukan sebagai dasar keputusan otomatis."
        )


def render_batch_prediction(model: Any, metadata: dict[str, Any]) -> None:
    st.subheader("Prediksi banyak mahasiswa melalui CSV")
    st.write(
        "Unggah file CSV yang memuat seluruh kolom fitur pada template. Kolom tambahan seperti Student_ID atau Status boleh disertakan; kolom tersebut tidak akan digunakan sebagai input model."
    )

    template = default_row(metadata)
    st.download_button(
        "Unduh template CSV",
        data=template.to_csv(index=False).encode("utf-8-sig"),
        file_name="template_input_mahasiswa.csv",
        mime="text/csv",
        use_container_width=False,
    )

    uploaded_file = st.file_uploader("Pilih file CSV mahasiswa", type=["csv"], key="batch_csv")
    if uploaded_file is None:
        st.info("Unggah CSV untuk memulai prediksi. Gunakan template agar nama kolom dan kode fitur sesuai.")
        return

    try:
        source = parse_uploaded_csv(uploaded_file)
    except Exception as exc:
        st.error(f"File CSV tidak dapat dibaca: {exc}")
        return

    st.write(f"Data terbaca: **{len(source):,} baris** dan **{len(source.columns)} kolom**.")
    st.dataframe(source.head(10), use_container_width=True)

    input_frame, missing, messages = prepare_input_frame(source, metadata)
    if missing:
        st.error("Kolom fitur wajib belum lengkap: " + ", ".join(missing))
        return

    errors = [message for message in messages if "berisi nilai nonnumerik" in message]
    warnings_list = [message for message in messages if message not in errors]
    if errors:
        for message in errors:
            st.error(message)
        return
    for message in warnings_list:
        st.warning(message)

    if st.button("Jalankan prediksi seluruh data", type="primary", use_container_width=True):
        if input_frame.empty:
            st.warning("File tidak memiliki baris data untuk diprediksi.")
            return
        with st.spinner("Model sedang memproses data mahasiswa..."):
            try:
                predictions, probabilities = predict_with_threshold(model, input_frame, metadata)
            except Exception as exc:
                st.error(f"Prediksi gagal. Periksa format dan nilai pada CSV. Detail: {exc}")
                return

        classes = [str(label) for label in model.classes_]
        results = source.copy()
        results["Predicted_Status"] = predictions
        for index, class_name in enumerate(classes):
            results[f"Probability_{class_name}"] = probabilities[:, index]
        dropout_index = classes.index("Dropout")
        results["Dropout_Probability"] = probabilities[:, dropout_index]

        st.success(f"Prediksi selesai untuk {len(results):,} mahasiswa.")
        count_cols = st.columns(3)
        predicted_counts = pd.Series(predictions).value_counts()
        count_cols[0].metric("Prediksi Dropout", f"{predicted_counts.get('Dropout', 0):,}")
        count_cols[1].metric("Prediksi Enrolled", f"{predicted_counts.get('Enrolled', 0):,}")
        count_cols[2].metric("Prediksi Graduate", f"{predicted_counts.get('Graduate', 0):,}")

        st.markdown("**Hasil prediksi**")
        st.dataframe(
            results.style.format({
                "Dropout_Probability": "{:.1%}",
                **{f"Probability_{name}": "{:.1%}" for name in classes},
            }),
            use_container_width=True,
            hide_index=True,
        )
        st.download_button(
            "Unduh hasil prediksi CSV",
            data=results.to_csv(index=False).encode("utf-8-sig"),
            file_name="hasil_prediksi_student_dropout.csv",
            mime="text/csv",
            type="primary",
            use_container_width=True,
        )


def main() -> None:
    st.title("🎓 Student Dropout Early Warning System")
    st.markdown(
        "**Jaya Jaya Institut** · Prototype Machine Learning untuk membantu mengidentifikasi mahasiswa yang berpotensi mengalami dropout."
    )

    try:
        model, metadata = load_assets()
    except Exception as exc:
        st.error(f"Aplikasi belum dapat memuat model: {exc}")
        st.info("Pastikan file `outputs/best_dropout_pipeline.joblib` dan `feature_metadata.json` tersedia bersama app.py.")
        st.stop()

    info_cols = st.columns(3)
    info_cols[0].metric("Model", "Random Forest")
    info_cols[1].metric("Jumlah fitur", str(len(metadata["features"])))
    info_cols[2].metric("Ambang keputusan Dropout", f"{decision_threshold(metadata):.2f}")

    st.caption(
        "Mode saat ini: prediksi sejak pendaftaran. Model tidak menggunakan nilai semester pertama atau kedua. "
        f"Prediksi Dropout digunakan bila probabilitas kelas Dropout >= {decision_threshold(metadata):.2f}."
    )
    st.divider()

    with st.sidebar:
        st.header("Tentang aplikasi")
        st.write(
            "Aplikasi ini menggunakan model klasifikasi untuk memperkirakan status mahasiswa sebagai Dropout, Enrolled, atau Graduate."
        )
        st.markdown("**Keluaran model**")
        st.write("- Status prediksi")
        st.write("- Probabilitas setiap kelas")
        st.write("- Probabilitas Dropout")
        st.write(f"- Ambang keputusan Dropout: {decision_threshold(metadata):.2f}")
        st.divider()
        st.caption("Versi prototype · Jaya Jaya Institut")

    tab_manual, tab_batch, tab_info = st.tabs([
        "Prediksi individual", "Prediksi CSV", "Informasi model"
    ])
    with tab_manual:
        render_manual_prediction(model, metadata)
    with tab_batch:
        render_batch_prediction(model, metadata)
    with tab_info:
        st.subheader("Informasi penggunaan")
        st.markdown(
            """
            **Target prediksi**
            - `Dropout`: mahasiswa diprediksi mengalami dropout.
            - `Enrolled`: mahasiswa diprediksi masih berstatus enrolled.
            - `Graduate`: mahasiswa diprediksi menyelesaikan pendidikan.

            **Fitur yang digunakan**
            Model menggunakan 24 fitur yang tersedia pada saat pendaftaran, termasuk jalur pendaftaran, program studi, nilai penerimaan, usia, latar belakang pendidikan, kondisi pembayaran, beasiswa, dan indikator ekonomi.

            **Batasan**
            - Hasil prediksi adalah estimasi berdasarkan pola data pelatihan, bukan kepastian.
            - Kode kategori harus mengikuti kode pada dataset/template.
            - Model adalah alat bantu *early warning*. Keputusan pendampingan tetap memerlukan verifikasi pihak kampus.
            - Model ini tidak boleh digunakan sebagai dasar tunggal untuk menolak layanan atau memberi sanksi kepada mahasiswa.
            """
        )


if __name__ == "__main__":
    main()
