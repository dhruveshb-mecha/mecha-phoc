Name:           phoc
Version:        0.51.0
Release:        0.1.dev%{?dist}
Summary:        Display compositor designed for phones (development build)

License:        GPL-3.0-or-later
URL:            https://gitlab.gnome.org/World/Phosh/phoc

%global gvdb_commit 4758f6fb7f889e074e13df3f914328f3eecb1fd3

Source1: https://gitlab.gnome.org/GNOME/gvdb/-/archive/%{gvdb_commit}/gvdb-%{gvdb_commit}.tar.gz

BuildRequires:  gcc
BuildRequires:  meson
BuildRequires:  cmake
BuildRequires:  /usr/bin/rst2man

BuildRequires:  pkgconfig(gio-2.0) >= 2.80
BuildRequires:  pkgconfig(glib-2.0) >= 2.80
BuildRequires:  pkgconfig(gobject-2.0) >= 2.80
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(gnome-desktop-3.0) >= 3.26
BuildRequires:  pkgconfig(libinput) >= 1.27.0
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(pixman-1) >= 0.43.4
BuildRequires:  pkgconfig(wayland-client) >= 1.23.1
BuildRequires:  pkgconfig(wayland-server) >= 1.23.1
BuildRequires:  pkgconfig(wayland-protocols) >= 1.15
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(gmobile)
BuildRequires:  pkgconfig(wlroots-0.19)
BuildRequires:  pkgconfig(gsettings-desktop-schemas)
BuildRequires:  pkgconfig(json-glib-1.0)

BuildRequires:  xorg-x11-server-Xvfb
BuildRequires:  dbus-daemon
BuildRequires:  mutter-common
BuildRequires:  xorg-x11-server-Xwayland

ExcludeArch:    i686

%description
Development build of Phoc using local working tree sources.

%prep
rm -rf %{_builddir}/phoc
cp -a /workspace %{_builddir}/phoc
cd %{_builddir}/phoc

# Inject missing subproject (gvdb)
tar -xf %{SOURCE1}
mv gvdb-%{gvdb_commit} subprojects/gvdb

%build
cd %{_builddir}/phoc
%meson -Dembed-wlroots=disabled -Dman=true
%meson_build

%install
cd %{_builddir}/phoc
%meson_install

# Install docs & licenses explicitly
mkdir -p %{buildroot}%{_datadir}/licenses/%{name}
cp -a LICENSES %{buildroot}%{_datadir}/licenses/%{name}/

install -Dm0644 README.md \
  %{buildroot}%{_datadir}/doc/%{name}/README.md

%check
cd %{_builddir}/phoc
xvfb-run -s -noreset sh <<EOF
%meson_test
EOF

%files
%license %{_datadir}/licenses/%{name}/LICENSES
%doc %{_datadir}/doc/%{name}/README.md

%{_bindir}/phoc
%{_bindir}/phoc-outputs-states
%{_datadir}/phoc
%{_datadir}/applications/mobi.phosh.Phoc.desktop
%{_datadir}/icons/hicolor/symbolic/apps/mobi.phosh.Phoc.svg
%{_datadir}/glib-2.0/schemas/sm.puri.phoc.gschema.xml
%{_mandir}/man1/phoc.1*
%{_mandir}/man1/phoc-outputs-states.1*
%{_mandir}/man5/phoc.gsettings.5*
%{_mandir}/man5/phoc.ini.5*

%changelog
* Thu Jan 16 2025 Dhruvesh <dhruveshb@mechasystems.com>
- Development RPM build from local working tree
