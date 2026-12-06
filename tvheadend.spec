%global commit 80f4b3a4fa75ca05324863e9abd8a41ca25cacdc
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261203

# Codecs declared with mismatching types, see
# https://github.com/tvheadend/tvheadend/issues/1732
%global _lto_cflags %nil

# OpenSSL 3 engines are deprecated (removed in OpenSSL 4), see
# https://fedoraproject.org/wiki/Changes/OpensslDeprecateEngine
%if 0%{?fedora} < 45
%global _preprocessor_defines %{?_preprocessor_defines} -DOPENSSL_NO_ENGINE
%endif

Name:           tvheadend
Version:        4.3^%{commitdate}git%{shortcommit}
Release:        1%{?dist}
Summary:        TV streaming server and digital video recorder

# - Source code is GPL-3.0-or-later, except:
#   - GPL-3.0-only: ExtJS and its extensions, tvhmeta
#   - GPL-2.0-or-later: src/redblack.h, src/muxer/ebml.c
#   - LGPL-2.1-or-later: src/avahi.c, src/parsers/
#   - LGPL-3.0-only: src/webui/static/{lovcombo,xcheckbox}/ and parts of
#     src/webui/static/app/extensions.js
#   - MIT: vendor/xdg-user-dirs/, smoothie.js, marked.js
# - Silk icons in vendor/famfamsilk/ are CC-BY-2.5
# - Noto icons in vendor/noto/ are Apache-2.0
# - npm modules of the Vue UI (Source2): check Source3 output at each update
License:        GPL-3.0-or-later AND GPL-3.0-only AND GPL-2.0-or-later AND LGPL-2.1-or-later AND LGPL-3.0-only AND MIT AND CC-BY-2.5 AND Apache-2.0 AND ISC
URL:            https://tvheadend.org/
Source0:        https://github.com/%{name}/%{name}/archive/%{commit}/%{name}-%{shortcommit}.tar.gz
Source1:        %{name}.sysusers
# Prebuilt Vue UI from upstream (JavaScript, CSS and HTML only): its npm build
# dependencies are not packaged. Run Source3 at each update
Source2:        webui-vue-84e1c479fad2b70db0a8ef430977f48b47ab6b024c43ead335023110a6dd3066.tgz
# Fetch Source2, print Provides and licenses of its npm modules, from Source0
Source3:        %{name}-vue-ui.sh
# Use system queue.h header
Patch0:         %{name}-4.3-use_system_queue.patch
# Fix build with hdhomerun
Patch1:         %{name}-4.3-hdhomerun.patch
# Add -C option to allow UI access without login at first run
Patch3:         %{name}-4.3-service.patch
# Fix system DTV scan tables path
Patch4:         %{name}-4.3-dtv_scan_tables.patch
# Enforcing system crypto policies, see
# https://fedoraproject.org/wiki/Packaging:CryptoPolicies
Patch5:         %{name}-4.3-crypto_policies.patch
# Disable ThreadSanitizer debugging code enabled by mistake with GCC >= 14
Patch6:         %{name}-4.3-thread_sanitizer.patch

BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  gzip
BuildRequires:  hdhomerun-devel
BuildRequires:  libdvbcsa-devel
BuildRequires:  make
BuildRequires:  pkgconfig(avahi-client)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(libswresample)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(liburiparser)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(vpx)
BuildRequires:  pkgconfig(x264)
BuildRequires:  pkgconfig(x265)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  python3-devel
BuildRequires:  %{py3_dist rcssmin}
BuildRequires:  %{py3_dist rjsmin}
BuildRequires:  systemd-rpm-macros
# Needed to backup configuration before upgrades
Requires:       bzip2
Requires:       tar
Requires:       %{py3_dist requests}
Requires:       dtv-scan-tables
# Bundled in the legacy ExtJS web interface
Provides:       bundled(js-extjs) = 3.4.1.1
Provides:       bundled(js-ext-ux-form-lovcombo)
Provides:       bundled(js-ext-ux-form-twindatetimefield) = 2.0
Provides:       bundled(js-ext-ux-form-xcheckbox)
Provides:       bundled(js-ext-ux-grid-progresscolumn) = 1.1
Provides:       bundled(js-ext-ux-grid-rowactions) = 1.0
Provides:       bundled(js-ext-ux-livegrid)
Provides:       bundled(js-ext-ux-multiselect) = 3.0
Provides:       bundled(js-marked) = 0.3.5
Provides:       bundled(js-smoothie) = 1.37
# Copylib in vendor/xdg-user-dirs/
Provides:       bundled(xdg-user-dirs)
# Bundled in the Vue web interface (Source2): replace with Source3 output at
# each update
Provides:       bundled(npm(@kurkle/color)) = 0.3.4
Provides:       bundled(npm(@primeuix/styled)) = 0.7.4
Provides:       bundled(npm(@primeuix/styles)) = 2.0.3
Provides:       bundled(npm(@primeuix/themes)) = 2.0.3
Provides:       bundled(npm(@primeuix/utils)) = 0.6.4
Provides:       bundled(npm(@primevue/core)) = 4.5.5
Provides:       bundled(npm(@primevue/icons)) = 4.5.5
Provides:       bundled(npm(@vue/devtools-api)) = 6.6.4
Provides:       bundled(npm(@vue/reactivity)) = 3.5.46
Provides:       bundled(npm(@vue/runtime-core)) = 3.5.46
Provides:       bundled(npm(@vue/runtime-dom)) = 3.5.46
Provides:       bundled(npm(@vue/shared)) = 3.5.46
Provides:       bundled(npm(chart.js)) = 4.5.1
Provides:       bundled(npm(fuse.js)) = 7.3.0
Provides:       bundled(npm(lucide-vue-next)) = 0.460.0
Provides:       bundled(npm(pinia)) = 2.3.1
Provides:       bundled(npm(primevue)) = 4.5.5
Provides:       bundled(npm(vue)) = 3.5.46
Provides:       bundled(npm(vue-demi)) = 0.14.10
Provides:       bundled(npm(vue-router)) = 4.6.4

%description
Tvheadend is a streaming server and Digital Video Recorder. It supports ATSC,
DVB-C(2), DVB-S(2), DVB-T(2), HDHomeRun, IPTV (UDP, HTTP), SAT>IP and Unix
Pipe as inputs.

It supports HTSP (native protocol), HTTP and SAT>IP as outputs.


%package -n python3-tvh
Summary:        HTSP client for Python
# htsmsg.py, htsp.py and log.py are GPL-3.0-only
License:        GPL-3.0-or-later AND GPL-3.0-only
BuildArch:      noarch
# No upstream dist-info metadata to generate them from
Provides:       %{py3_dist tvh} = %{version}
Provides:       python%{python3_version}dist(tvh) = %{version}

%description -n python3-tvh
%{summary}.


%prep
%autosetup -n %{name}-%{commit} -p0

# Delete bundled system headers and tools
rm -r vendor/{dvb-api,include,rcssmin-*,rjsmin-*}/

# Remove shebang
for i in lib/py/tvh/*.py; do
    [[ $i =~ /tv_meta_ ]] && continue
    sed '1{\@^#!\s*/usr/bin/env\s\+python@d}' $i >$i.new && \
    touch -r $i $i.new && \
    mv $i.new $i
done


%build
echo "%{version}-%{release}" >rpm/version
# Build with system components only, no download:
# - dvbscan: DTV scan tables from dtv-scan-tables
# - ffmpeg_static, hdhomerun_static: system FFmpeg and libhdhomerun
# - vue_build, vue_cache: prebuilt Vue UI from Source2, not built with npm
# Enable features off by default: HDHomeRun tuners, FDK AAC encoder of FFmpeg
# for transcoding, systemd notifications
# Do not fail on warnings of newer GCC versions
%configure \
    --disable-dvbscan \
    --disable-ffmpeg_static \
    --disable-hdhomerun_static \
    --disable-vue_build \
    --enable-vue_cache \
    --enable-hdhomerun_client \
    --enable-libfdkaac \
    --enable-libsystemd_daemon \
    --nowerror \
    --python=%{python3}

%make_build \
    V=1 \
    VUE_FILE_CACHE=$(dirname %{SOURCE2}) \
    RUN_CSS="%{python3} %{python3_sitearch}/rcssmin.py" \
    RUN_JS="%{python3} %{python3_sitearch}/rjsmin.py"


%install
%make_install

install -Dpm 0644 %{SOURCE1} $RPM_BUILD_ROOT%{_sysusersdir}/%{name}.conf

%py3_shebang_fix $RPM_BUILD_ROOT%{_bindir}/{*.py,tvhmeta}

install -Dpm 0644 rpm/%{name}.service $RPM_BUILD_ROOT%{_unitdir}/%{name}.service
install -Dpm 0644 rpm/%{name}.sysconfig $RPM_BUILD_ROOT%{_sysconfdir}/sysconfig/%{name}

install -dm 0755 $RPM_BUILD_ROOT%{_sharedstatedir}/%{name}/

# Install Python bindings
install -dm 0755 $RPM_BUILD_ROOT%{python3_sitelib}/
cp -a lib/py/tvh/ $RPM_BUILD_ROOT%{python3_sitelib}/
# tv_meta_*.py are installed as scripts, tsreader.py is a debugging tool
# outside the HTSP client, used nowhere and never importable
rm $RPM_BUILD_ROOT%{python3_sitelib}/tvh/{tsreader,tv_meta_*}.py

# Fix permissions
chmod 0644 $RPM_BUILD_ROOT%{_mandir}/man1/%{name}.1


%check
%py3_check_import tvh tvh.dvb_charset_tables tvh.htsmsg tvh.htsp tvh.log


%post
%systemd_post %{name}.service


%preun
%systemd_preun %{name}.service


%postun
%systemd_postun_with_restart %{name}.service


%files
%doc CONTRIBUTING.md README.md
%license LICENSE.md vendor/noto/LICENSE vendor/ext-3.4.1/license.txt vendor/ext-3.4.1/gpl-3.0.txt
%{_bindir}/%{name}
%{_bindir}/tv_meta_tmdb.py
%{_bindir}/tv_meta_tvdb.py
%{_bindir}/tvhmeta
%{_datadir}/%{name}/
%{_unitdir}/%{name}.service
%config(noreplace) %{_sysconfdir}/sysconfig/%{name}
%attr(-,%{name},%{name}) %dir %{_sharedstatedir}/%{name}/
%{_sysusersdir}/%{name}.conf
%{_mandir}/man1/%{name}.1*


%files -n python3-tvh
%license LICENSE.md
%{python3_sitelib}/tvh/


%changelog
* Sun Dec 06 2026 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.3^20261203git80f4b3a-1
- Update to latest snapshot
- Ship the new web interface
- Fix debug mode for developers enabled by mistake
- Access DVB devices through video group membership
- Drop tsreader from python3-tvh, an unused debugging tool that never worked

* Sat Aug 22 2026 Leigh Scott <leigh123linux@gmail.com> - 4.3^20260623git80729d2-17
- Rebuild for new ffmpeg

* Sun Aug 02 2026 RPM Fusion Release Engineering <leigh123linux@rpmfusion.org> - 4.3^20260623git80729d2-16
- Rebuilt for https://fedoraproject.org/wiki/Fedora_45_Mass_Rebuild

* Thu Jul 02 2026 Nicolas Chauvet <kwizart@gmail.com> - 4.3^20260623git80729d2-15
- Update snapshot

* Tue Feb 17 2026 Sérgio Basto <sergio@serjux.com> - 4.3^20260206git9968e6f-14
- Update to a newer snapshot
- tvheadend fails due to warnings being treated as errors (and the code is not C23-ready,) so
  global _pkg_extra_cflags -std=gnu17 -Wno-unused-but-set-variable -Wno-format-truncation

* Mon Feb 02 2026 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3^20241008git26ec161-13
- Rebuilt for https://fedoraproject.org/wiki/Fedora_44_Mass_Rebuild

* Wed Nov 05 2025 Leigh Scott <leigh123linux@gmail.com> - 4.3^20241008git26ec161-12
- Rebuild for ffmpeg-8.0

* Sun Jul 27 2025 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3^20241008git26ec161-11
- Rebuilt for https://fedoraproject.org/wiki/Fedora_43_Mass_Rebuild

* Tue Jan 28 2025 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3^20241008git26ec161-10
- Rebuilt for https://fedoraproject.org/wiki/Fedora_42_Mass_Rebuild

* Sun Oct 13 2024 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.3^20241008git26ec161-9
- Update to latest snapshot

* Sun Aug 11 2024 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.3^20240810git49ac938-8
- Update to latest snapshot
- Fix FTBFS because of OpenSSL engine depreciation

* Fri Aug 02 2024 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3^20240111gitc9b38a8-7
- Rebuilt for https://fedoraproject.org/wiki/Fedora_41_Mass_Rebuild

* Thu Jun 13 2024 Leigh Scott <leigh123linux@gmail.com> - 4.3^20240111gitc9b38a8-6
- Rebuilt for Python 3.13

* Sun Feb 04 2024 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3^20240111gitc9b38a8-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_40_Mass_Rebuild

* Fri Jan 12 2024 Sérgio Basto <sergio@serjux.com> - 4.3^20240111gitc9b38a8-4
- Update to latest snapshot
- Fix rfbz #6840 Crash on Fedora 38 and Fedora 39

* Wed Aug 02 2023 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3^20230408gitf32c7c5-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_39_Mass_Rebuild

* Sat Jul 08 2023 Leigh Scott <leigh123linux@gmail.com> - 4.3^20230408gitf32c7c5-2
- Rebuilt for Python 3.12

* Tue Apr 04 2023 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.3^20230408gitf32c7c5-1
- Update to latest snapshot
- Fix build with FFmpeg 6
- Switch to SPDX license identifiers

* Wed Aug 17 2022 Leigh Scott <leigh123linux@gmail.com> - 4.3-9.20220330git2bf1629
- Set pkgconfig path for compat-ffmpeg4

* Mon Aug 08 2022 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3-8.20220330git2bf1629
- Rebuilt for https://fedoraproject.org/wiki/Fedora_37_Mass_Rebuild and ffmpeg
  5.1

* Sat Jun 25 2022 Robert-André Mauchin <zebob.m@gmail.com> - 4.3-7.20220330git2bf1629
- Rebuilt for Python 3.11

* Mon Apr 04 2022 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.3-6.20220330git2bf1629
- Update to latest snapshot
- Add workaround to build with GCC 12
- Force build with FFmpeg 4.0

* Wed Feb 09 2022 RPM Fusion Release Engineering <sergiomb@rpmfusion.org> - 4.3-5.20210724git6efa411
- Rebuilt for https://fedoraproject.org/wiki/Fedora_36_Mass_Rebuild

* Fri Nov 12 2021 Leigh Scott <leigh123linux@gmail.com> - 4.3-4.20210724git6efa411
- Rebuilt for new ffmpeg snapshot

* Tue Aug 03 2021 RPM Fusion Release Engineering <leigh123linux@gmail.com> - 4.3-3.20210724git6efa411
- Rebuilt for https://fedoraproject.org/wiki/Fedora_35_Mass_Rebuild

* Tue Jul 27 2021 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.3-3.20210724git6efa411
- Update to latest snapshot
- Drop any dependency to libavresample (fix RHBZ #5352)

* Sat Jul 10 2021 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.3-1.20210612giteb59284
- Update to latest snapshot

* Tue Jun 15 2021 Leigh Scott <leigh123linux@gmail.com> - 4.2.8-15
- Rebuild for python-3.10

* Thu Feb 04 2021 RPM Fusion Release Engineering <leigh123linux@gmail.com> - 4.2.8-14
- Rebuilt for https://fedoraproject.org/wiki/Fedora_34_Mass_Rebuild

* Fri Jan  1 2021 Leigh Scott <leigh123linux@gmail.com> - 4.2.8-13
- Rebuilt for new ffmpeg snapshot

* Thu Aug 20 2020 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.2.8-12
- Fix F33 FTBFS

* Tue Aug 18 2020 RPM Fusion Release Engineering <leigh123linux@gmail.com> - 4.2.8-11
- Rebuilt for https://fedoraproject.org/wiki/Fedora_33_Mass_Rebuild

* Wed Jun 03 2020 Sérgio Basto <sergio@serjux.com> - 4.2.8-10
- Fix building with -fno-common (default from GCC 10)

* Sat May 30 2020 Leigh Scott <leigh123linux@gmail.com> - 4.2.8-9
- Rebuild for python-3.9

* Wed Mar 11 2020 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.2.8-8
- Fix build with hdhomerun >= 20190621
- Fix build with GCC 10

* Sat Feb 22 2020 RPM Fusion Release Engineering <leigh123linux@googlemail.com> - 4.2.8-7
- Rebuild for ffmpeg-4.3 git

* Wed Feb 05 2020 RPM Fusion Release Engineering <leigh123linux@gmail.com> - 4.2.8-6
- Rebuilt for https://fedoraproject.org/wiki/Fedora_32_Mass_Rebuild

* Sat Aug 24 2019 Leigh Scott <leigh123linux@gmail.com> - 4.2.8-5
- Rebuild for python-3.8

* Wed Aug 07 2019 Leigh Scott <leigh123linux@gmail.com> - 4.2.8-4
- Rebuild for new ffmpeg version

* Tue Mar 12 2019 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.2.8-3
- Fix build with GCC 9

* Mon Mar 04 2019 RPM Fusion Release Engineering <leigh123linux@gmail.com> - 4.2.8-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_30_Mass_Rebuild

* Wed Jan 16 2019 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.2.8-1
- Update to 4.2.8

* Fri Dec 14 2018 Nicolas Chauvet <kwizart@gmail.com> - 4.2.7-4
- Rework for python2/3

* Sat Dec 08 2018 Nicolas Chauvet <kwizart@gmail.com> - 4.2.7-3
- Avoid dtv-scan-tables on non-fedora for now

* Sat Nov 17 2018 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.2.7-2
- Use system versions of rcssmin and rjsmin during build
- Install Python bindings

* Tue Oct 09 2018 Mohamed El Morabity <melmorabity@fedoraproject.org> - 4.2.7-1
- Update to 4.2.7
- Remove patches merges upstream
- Use Python 3 for build
