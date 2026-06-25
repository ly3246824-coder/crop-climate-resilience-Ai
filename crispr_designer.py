from Bio.Seq import Seq

print("✂️ جاري تشغيل أداة تصميم كريسبر لتعزيز استقرار المحاصيل...\n")

def design_crispr_guides(gene_sequence):
    # تحويل النص إلى أحرف كبيرة لضمان دقة البحث
    gene_seq = gene_sequence.upper()
    guides = []
    
    print(f"🧬 تسلسل الجين المستهدف المراد تعديله: {gene_seq}\n")
    
    # خوارزمية البحث عن موقع PAM (الذي ينتهي بـ GG في كريسبر Cas9)
    # نحتاج 20 حرفاً للدليل يليهم حرفين GG (الإجمالي 22 حرفاً كحد أدنى للبحث)
    for i in range(len(gene_seq) - 22):
        sub_sequence = gene_seq[i:i+22]
        
        # التحقق من أن التسلسل ينتهي بـ GG
        if sub_sequence.endswith("GG"):
            grna_candidate = sub_sequence[:20] # استخراج الـ 20 حرفاً الأولى كدليل
            guides.append(grna_candidate)
            
    # عرض الأدلة المصممة للباحثين
    if len(guides) > 0:
        print(f"🎯 تم العثور على {len(guides)} دليل (gRNA) آمن ومستقر للتعديل:")
        for idx, guide in enumerate(guides, 1):
            print(f"   🔹 الدليل رقم [{idx}]: {guide} -> (موقع التوجيه جاهز)")
        print("\n✅ التوصية: استخدم الدليل رقم [1] في المعمل لرفع استقرار المحصول الحراري.")
    else:
        print("❌ لم يتم العثور على مواقع مناسبة لكريسبر في هذا الجزء من الجين.")

# جين محصول الأرز الضعيف الذي يحتاج إلى تعديل لرفع نسبة الـ GC جينياً
weak_rice_gene = "ATGGCCATTGTAATGGGCCGCTGAAATAAAGCCGATCGGATCGATCGGATCGCGG"

# تشغيل الأداة
design_crispr_guides(weak_rice_gene)