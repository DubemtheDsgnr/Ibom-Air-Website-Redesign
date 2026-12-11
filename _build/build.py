"""Build the Ibom Air concept site: python3 _build/build.py"""
import p_home, p_product, p_content, p_auth, p_blog
for m in (p_home, p_product, p_content, p_auth, p_blog):
    m.build()
print('built')
