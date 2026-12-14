"""Build the Ibom Air concept site: python3 _build/build.py"""
import p_home, p_product, p_content, p_portal, p_blog, p_case, p_search
for m in (p_home, p_product, p_content, p_portal, p_blog, p_case):
    m.build()
p_search.build()
print('built')
