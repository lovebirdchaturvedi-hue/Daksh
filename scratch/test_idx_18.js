function toggleDrawer() {
        const drawer = document.getElementById('sideDrawer');
        const overlay = document.getElementById('drawerOverlay');
        if(drawer && overlay) {
            drawer.classList.toggle('active');
            overlay.classList.toggle('active');
        }
    }