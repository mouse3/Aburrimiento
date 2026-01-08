import cv2
from cv2 import (rotate, ROTATE_90_CLOCKWISE, cvtColor, COLOR_RGB2GRAY, 
                Laplacian, CV_64F, perspectiveTransform, BFMatcher, NORM_L2,
                findHomography, RANSAC, warpPerspective, pyrDown, pyrUp,
                boundingRect)
import numpy as np
import os
from tqdm import tqdm

# ============================================================
# Funciones auxiliares
# ============================================================

def correct_rotation(img):
    h, w = img.shape[:2]
    if h > w:
        img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    return img

def compute_sharpness_weight(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    return cv2.Laplacian(gray, cv2.CV_64F).var() + 1e-5

def get_transformed_corners(img, H):
    h, w = img.shape[:2]
    corners = np.array([[0,0],[w,0],[w,h],[0,h]], dtype=np.float32).reshape(-1,1,2)
    transformed = cv2.perspectiveTransform(corners, H)
    return transformed

# ============================================================
# Alineamiento con SIFT + Homografía
# ============================================================

def align_images_full_canvas(reference, images, nfeatures=5000, ratio_test=0.7):
    aligned_images = []
    Hs = [np.eye(3, dtype=np.float32)]
    ref_gray = cv2.cvtColor(reference, cv2.COLOR_RGB2GRAY)
    sift = cv2.SIFT_create(nfeatures=nfeatures)
    kp1, des1 = sift.detectAndCompute(ref_gray, None)

    for img in tqdm(images, desc="Alineando imágenes"):
        img = correct_rotation(img)
        img_gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
        kp2, des2 = sift.detectAndCompute(img_gray, None)

        bf = cv2.BFMatcher(cv2.NORM_L2)
        matches = bf.knnMatch(des1, des2, k=2)
        good = [m for m,n in matches if m.distance < ratio_test*n.distance]

        if len(good) < 4:
            H = np.eye(3)
        else:
            src_pts = np.float32([kp1[m.queryIdx].pt for m in good]).reshape(-1,1,2)
            dst_pts = np.float32([kp2[m.trainIdx].pt for m in good]).reshape(-1,1,2)
            H, _ = cv2.findHomography(dst_pts, src_pts, cv2.RANSAC, 3.0)

        Hs.append(H)

    # Calcular canvas completo
    all_corners = []
    for img, H in zip([reference]+images, Hs):
        all_corners.append(get_transformed_corners(img, H))
    all_corners = np.concatenate(all_corners, axis=0)
    x_min, y_min = np.floor(all_corners.min(axis=0)[0]).astype(int)
    x_max, y_max = np.ceil(all_corners.max(axis=0)[0]).astype(int)
    canvas_w = x_max - x_min
    canvas_h = y_max - y_min
    offset = np.array([[1,0,-x_min],[0,1,-y_min],[0,0,1]], dtype=np.float32)

    # Warp todas las imágenes al canvas
    for img, H in zip([reference]+images, Hs):
        H_canvas = offset @ H
        warped = cv2.warpPerspective(img, H_canvas, (canvas_w, canvas_h))
        aligned_images.append(warped)

    return aligned_images

# ============================================================
# Fusión ponderada + pirámide Laplaciana
# ============================================================

def fuse_images_weighted_pyramid(images, levels=3):
    n_images = len(images)
    weights = np.array([compute_sharpness_weight(img) for img in images])
    weights = weights / np.sum(weights)

    # Pirámides laplacianas
    lp_images = []
    for img in images:
        gp = [img.astype(np.float32)]
        for i in range(levels):
            gp.append(cv2.pyrDown(gp[-1]))
        lp = []
        for i in range(levels):
            size = (gp[i].shape[1], gp[i].shape[0])
            GE = cv2.pyrUp(gp[i+1], dstsize=size)
            L = gp[i] - GE
            lp.append(L)
        lp.append(gp[-1])
        lp_images.append(lp)

    fused_pyr = []
    for level in range(levels+1):
        fused_level = np.zeros_like(lp_images[0][level])
        for idx in range(n_images):
            fused_level += lp_images[idx][level] * weights[idx]
        fused_pyr.append(fused_level)

    # Reconstruir
    fused = fused_pyr[-1]
    for level in range(levels-1,-1,-1):
        size = (fused_pyr[level].shape[1], fused_pyr[level].shape[0])
        fused = cv2.pyrUp(fused, dstsize=size) + fused_pyr[level]

    fused = np.clip(fused, 0, 255).astype(np.uint8)
    return fused

# ============================================================
# Recorte automático de bordes negros
# ============================================================

def crop_black_borders(img):
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    _, thresh = cv2.threshold(gray, 1, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return img
    x,y,w,h = cv2.boundingRect(contours[0])
    return img[y:y+h, x:x+w]

# ============================================================
# Pipeline con opción de recorte
# ============================================================

def superpose_images_with_option(carpeta, crop_option):
    archivos = sorted([os.path.join(carpeta, f) for f in os.listdir(carpeta)
                        if f.lower().endswith((".png",".jpg",".jpeg"))])
    if not archivos:
        raise RuntimeError(f"No se encontraron imágenes en {carpeta}.")
    if len(archivos) < 2:
        raise ValueError("Se necesitan al menos dos imágenes.")

    print("Cargando imágenes...")
    imgs = []
    for f in archivos:
        img = cv2.imread(f)
        if img is None:
            raise ValueError(f"No se pudo leer {f}")
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        imgs.append(img)

    aligned = align_images_full_canvas(imgs[0], imgs[1:])
    fused = fuse_images_weighted_pyramid(aligned)

    if crop_option == 1:
        fused = crop_black_borders(fused)

    output_path = "resultado_superpuesto_final.png"
    cv2.imwrite(output_path, cv2.cvtColor(fused, cv2.COLOR_RGB2BGR))
    print(f"\n✅ Imagen final guardada en: {os.path.abspath(output_path)}")

# ============================================================
# Menú principal
# ============================================================


#carpeta = "imagenes1"
#print("Opciones de salida:")
#print("1. Conservar todo el canvas (no recortar)")
#print("2. Recortar bordes negros automáticamente")
#superpose_images_with_option(carpetas, archivos, opcion=) #Opcion : str = 1 o 2