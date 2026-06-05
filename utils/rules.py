"""
Rule-based validation system untuk mengevaluasi kelengkapan pangan
Berdasarkan prinsip Isi Piringku
"""


def get_status_info_rule_based(detected_groups):
    """
    Rule-based system untuk menentukan status kelengkapan pangan
    
    Args:
        detected_groups: List of detected food groups dengan format:
                        [{"nama": "...", "ada": True/False}, ...]
        
    Returns:
        tuple: (status_text, status_class, status_description)
    """
    
    if detected_groups is None:
        return (
            "BELUM ADA DETEKSI",
            "status-incomplete",
            "Silakan deteksi menu terlebih dahulu."
        )
    
    group_dict = {group["nama"]: group["ada"] for group in detected_groups}
    
    has_carbs = group_dict.get("Makanan Pokok", False)
    has_protein = group_dict.get("Lauk Pauk", False)
    has_sayur = group_dict.get("Sayuran", False)
    has_buah = group_dict.get("Buah", False)
    has_veg_fruit = has_sayur or has_buah
    
    detected_count = sum(1 for g in detected_groups if g["ada"])
    
    # Rule 1: Tidak ada yang terdeteksi
    if detected_count == 0:
        return (
            "TIDAK TERDETEKSI",
            "status-incomplete",
            "Tidak ada kelompok pangan yang terdeteksi. Silakan upload gambar yang lebih jelas."
        )
    
    # Rule 2: Hanya 1 kelompok pangan
    if detected_count == 1:
        return (
            "TIDAK LENGKAP",
            "status-incomplete",
            "Hanya 1 kelompok pangan terdeteksi. Tidak memenuhi prinsip Isi Piringku."
        )
    
    # Rule 3: 2 kelompok pangan
    if detected_count == 2:
        if not has_carbs:
            return (
                "TIDAK LENGKAP",
                "status-incomplete",
                "Karbohidrat wajib ada dalam menu Anda."
            )
        if not has_protein:
            return (
                "TIDAK LENGKAP",
                "status-incomplete",
                "Protein wajib ada dalam menu Anda."
            )
        if (has_carbs and has_veg_fruit) and not has_protein:
            return (
                "TIDAK LENGKAP",
                "status-incomplete",
                "Protein wajib ada dalam menu Anda."
            )
        if (has_sayur and has_buah) and not has_carbs and not has_protein:
            return (
                "TIDAK LENGKAP",
                "status-incomplete",
                "Karbohidrat dan protein wajib ada dalam menu Anda."
            )
        if (has_carbs and has_protein) and not has_veg_fruit:
            return (
                "KURANG LENGKAP",
                "status-lacking",
                "Sayuran/buah masih kurang. Tambahkan lebih banyak sayuran dan buah."
            )
    
    # Rule 4: 3 kelompok pangan
    if detected_count == 3:
        if not has_carbs:
            return (
                "TIDAK LENGKAP",
                "status-incomplete",
                "Karbohidrat wajib ada dalam menu Anda."
            )
        if not has_protein:
            return (
                "TIDAK LENGKAP",
                "status-incomplete",
                "Protein wajib ada dalam menu Anda."
            )
        if has_carbs and has_protein and has_veg_fruit:
            return (
                "HAMPIR LENGKAP",
                "status-almost",
                "Hampir memenuhi semua kelompok pangan. Menu Anda sudah baik!"
            )
    
    # Rule 5: 4 kelompok pangan (sempurna)
    if detected_count == 4:
        return (
            "LENGKAP",
            "status-complete",
            "Selamat! Menu Anda sudah memenuhi prinsip Isi Piringku dengan sempurna."
        )
    
    # Default
    return (
        "TIDAK LENGKAP",
        "status-incomplete",
        "Menu Anda belum memenuhi standar gizi seimbang."
    )