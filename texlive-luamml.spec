%global tl_name luamml
%global tl_revision 79442

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.9.2
Release:	%{tl_revision}.1
Summary:	Automatically generate MathML from LuaLaTeX math mode material
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/luamml
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luamml.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luamml.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luamml.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
LuaMML is an experimental package to automatically generate a MathML
representation of mathematical expressions written in LuaLaTeX
documents. These MathML representations can be used for improving
accessibility or to ease conversion into new output formats like HTML.

