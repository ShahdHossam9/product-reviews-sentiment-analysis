from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

doc = Document()

# Define styles
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# Title
heading = doc.add_heading('Additional References for Sentiment Analysis Thesis', level=1)
for run in heading.runs:
    run.font.name = 'Times New Roman'

doc.add_paragraph("You can copy and paste the following additional academic references directly into your Bibliography/References chapter. These are highly cited, foundational, and recent papers relevant to Sentiment Analysis, Machine Learning, and Text Representation.\n")

refs = [
    "Turney, P. D. (2002). Thumbs up or thumbs down? Semantic orientation applied to unsupervised classification of reviews. In Proceedings of the 40th annual meeting of the Association for Computational Linguistics (pp. 417-424).",
    "Medhat, W., Hassan, A., & Korashy, H. (2014). Sentiment analysis algorithms and applications: A survey. Ain Shams engineering journal, 5(4), 1093-1113.",
    "Kowsari, K., Jafari Meimandi, K., Heidarysafa, M., Mendu, S., Barnes, L., & Brown, D. (2019). Text classification algorithms: A survey. Information, 10(4), 150.",
    "Baccianella, S., Esuli, A., & Sebastiani, F. (2010). Sentiwordnet 3.0: an enhanced lexical resource for sentiment analysis and opinion mining. In Lrec (Vol. 10, No. 2010, pp. 2200-2204).",
    "Joulin, A., Grave, E., Bojanowski, P., & Mikolov, T. (2017). Bag of tricks for efficient text classification. In Proceedings of the 15th Conference of the European Chapter of the Association for Computational Linguistics (pp. 427-431).",
    "Prabhat, A., & Khullar, V. (2017). Sentiment classification on big data using Naïve Bayes and Logistic Regression. In 2017 International Conference on Computer Communication and Informatics (ICCCI) (pp. 1-5). IEEE.",
    "Dang, N. C., Moreno-García, M. N., & De la Prieta, F. (2020). Sentiment analysis based on deep learning: A comparative study. Electronics, 9(3), 483.",
    "Rani, S., & Kumar, P. (2019). A sentiment analysis system to improve teaching and learning. Computer, 52(4), 36-43."
]

for ref in refs:
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    p.add_run(ref)

doc.save('more_references.docx')
