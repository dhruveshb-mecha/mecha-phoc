FROM fedora:43

# ---- Base tooling ----
RUN dnf -y install \
    rpm-build rpmdevtools rpmlint \
    meson ninja gcc gcc-c++ cmake \
    pkgconfig \
    wayland-devel wayland-protocols-devel \
    wlroots-devel \
    gmobile-devel \
    gnome-desktop3-devel \
    glib2-devel gsettings-desktop-schemas-devel \
    libinput-devel libdrm-devel pixman-devel \
    libxkbcommon-devel \
    xorg-x11-server-Xvfb \
    dbus-daemon mutter-common xorg-x11-server-Xwayland \
    python3-docutils tree \
 && dnf clean all

# ---- RPM build tree ----
RUN rpmdev-setuptree

# ---- Workspace ----
WORKDIR /workspace


# ---- Default: interactive shell ----
CMD ["/bin/bash"]
