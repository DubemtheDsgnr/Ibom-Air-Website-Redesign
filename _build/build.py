"""Build the Ibom Air concept site: python3 _build/build.py"""
import p_home, p_product, p_content
for m in (p_home, p_product, p_content):
    m.build()
print('built')
