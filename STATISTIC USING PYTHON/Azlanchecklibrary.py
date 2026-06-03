# check_libraries.py
import sys

# List of libraries to check
libraries = {
    'numpy': 'np',
    'pandas': 'pd',
    'matplotlib': 'plt',
    'seaborn': 'sns',
    'sklearn': 'sklearn',  # scikit-learn
    'scipy': 'sp',
    'statsmodels': 'sm',
    'plotly': 'px'
}

print("=" * 50)
print("Python Data Science Libraries Check")
print("=" * 50)
print(f"Python version: {sys.version}\n")

installed = []
missing = []

for lib, alias in libraries.items():
    try:
        if lib == 'sklearn':
            import sklearn
            version = sklearn.__version__
        elif lib == 'plotly':
            import plotly.express as px
            import plotly
            version = plotly.__version__
        else:
            module = __import__(lib)
            version = module.__version__
        
        installed.append((lib, version))
        print(f"✅ {lib:15} - version {version}")
        
    except ImportError:
        missing.append(lib)
        print(f"❌ {lib:15} - NOT INSTALLED")

print("\n" + "=" * 50)
print(f"Summary: {len(installed)}/{len(libraries)} libraries installed")

if missing:
    print(f"\nMissing libraries: {', '.join(missing)}")
    print("\nInstall missing libraries with:")
    print(f"pip install {' '.join(missing)}")
else:
    print("\n🎉 All libraries are successfully installed!")