from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

def analyze_crop_genes(fasta_file):
    print("🚀 بدء تحليل جينوم المحصول لمواجهة التغير المناخي...\n")
    
    # قراءة ملف الـ FASTA خطوة بخطوة
    for record in SeqIO.parse(fasta_file, "fasta"):
        print(f"📌 اسم الجين: {record.id}")
        print(f"🧬 تسلسل الـ DNA الحجم: {len(record.seq)} حرف")
        
        # حساب نسبة الـ GC في الجين لتقييم استقراره الحراري
        # نقوم بضرب الناتج في 100 لتحويله إلى نسبة مئوية
        gc_content = gc_fraction(record.seq) * 100
        print(f"🌡️ نسبة الاستقرار الحراري (GC Content): {gc_content:.2f}%")
        
        # تقييم أولي بناءً على النسبة
        if gc_content > 45:
            print("✅ النتيجة: هذا الجين مرشح قوي لتحمل درجات الحرارة العالية (مستقر جينياً).")
        else:
            print("⚠️ النتيجة: هذا الجين ضعيف الاستقرار الحراري، قد يحتاج لتعديل بكريسبر.")
            
        print("-" * 50)

# تشغيل الدالة على الملف الذي قمنا بإنشائه
analyze_crop_genes("crop_genome.fasta.txt")