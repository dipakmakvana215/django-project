/*  ---------------------------------------------------
    Template Name: Phozogy
    Description:  Phozogy photography HTML Template
    Author: Colorlib
    Author URI: https://colorlib.com
    Version: 1.0
    Created: Colorlib
---------------------------------------------------------  */

'use strict';

(function ($) {

    /*------------------
        Preloader
    --------------------*/
    $(window).on('load', function () {
        $(".loader").fadeOut();
        $("#preloder").delay(200).fadeOut("slow");
    });

    /*------------------
        Background Set
    --------------------*/
    $('.set-bg').each(function () {
        var bg = $(this).data('setbg');
        $(this).css('background-image', 'url(' + bg + ')');
    });

    // Search model
    $('.search-switch').on('click', function () {
        $('.search-model').fadeIn(400);
    });

    $('.search-close-switch').on('click', function () {
        $('.search-model').fadeOut(400, function () {
            $('#search-input').val('');
        });
    });

    // Isotppe Filter
    $(".filter-controls li").on('click', function() {
        var filterData = $(this).attr("data-filter");

        $(".portfolio-filter, .gallery-filter").isotope({
            filter: filterData,
        });

        $(".filter-controls li").removeClass('active');
        $(this).addClass('active');
    });

    $(".portfolio-filter, .gallery-filter").isotope({
        itemSelector: '.pf-item, .gf-item',
        percentPosition: true,
        masonry: {
        // use element for option
        columnWidth: '.pf-item, .gf-item',
        horizontalOrder: true,
      }
    });

    //Masonary
    $('.portfolio-details-pic').masonry({
        itemSelector: '.pdp-item',
        columnWidth: '.pdp-item'
    });

    /*------------------
		Navigation
	--------------------*/
    $(".mobile-menu").slicknav({
        prependTo: '#mobile-menu-wrap',
        allowParentLinks: true
    });

    /*------------------
        Carousel Slider
    --------------------*/
    var hero_s = $(".hs-slider");
    hero_s.owlCarousel({
        loop: true,
        margin: 0,
        nav: true,
        items: 1,
        dots: false,
        animateOut: 'fadeOut',
        animateIn: 'fadeIn',
        navText: ['<span class="arrow_carrot-left"></span>', '<span class="arrow_carrot-right"></span>'],
        smartSpeed: 1200,
        autoHeight: false,
        autoplay: true
    });

    /*------------------
        Team Slider
    --------------------*/
    $(".categories-slider").owlCarousel({
        loop: true,
        margin: 20,
        items: 3,
        dots: false,
        nav: true,
        navText: ['<span class="arrow_carrot-left"></span>', '<span class="arrow_carrot-right"></span>'],
        stagePadding: 120,
        smartSpeed: 1200,
        autoHeight: false,
        autoplay: true,
        responsive: {
            0: {
                items: 1,
                stagePadding: 0
            },
            768: {
                items: 2,
                stagePadding: 0
            },
            992: {
                items: 2
            },
            1200: {
                items: 3
            }
        }
    });

    /*------------------
        Image Popup
    --------------------*/
    $('.image-popup').magnificPopup({
        type: 'image'
    });

    /*------------------
        Video Popup
    --------------------*/
    $('.video-popup').magnificPopup({
        type: 'iframe'
    });

    /*------------------
        Load More Button
    --------------------*/
    var itemsToShow = 4;
    var currentPage = 1;

    // Array of additional portfolio items to load
    var morePortfolioItems = [
        {
            image: 'img/portfolio/pf-1.jpg',
            title: 'COLORS SPEAK',
            category: 'fashion'
        },
        {
            image: 'img/portfolio/pf-2.jpg',
            title: 'COLORS SPEAK',
            category: 'lifestyle'
        },
        {
            image: 'img/portfolio/pf-3.jpg',
            title: 'COLORS SPEAK',
            category: 'natural'
        },
        {
            image: 'img/portfolio/pf-4.jpg',
            title: 'COLORS SPEAK',
            category: 'wedding'
        },
        {
            image: 'img/portfolio/pf-5.jpg',
            title: 'COLORS SPEAK',
            category: 'videos'
        },
        {
            image: 'img/portfolio/pf-6.jpg',
            title: 'COLORS SPEAK',
            category: 'fashion'
        },
        {
            image: 'img/portfolio/pf-7.jpg',
            title: 'COLORS SPEAK',
            category: 'lifestyle'
        },
        {
            image: 'img/portfolio/pf-8.jpg',
            title: 'COLORS SPEAK',
            category: 'natural'
        }
    ];

    var moreGalleryItems = [
        {
            image: 'img/gallery/gallery-1.jpg',
            category: 'fashion',
            height: ''
        },
        {
            image: 'img/gallery/gallery-2.jpg',
            category: 'lifestyle',
            height: 'small-height'
        },
        {
            image: 'img/gallery/gallery-3.jpg',
            category: 'natural',
            height: 'large-small-height'
        },
        {
            image: 'img/gallery/gallery-4.jpg',
            category: 'wedding',
            height: 'medium-small-height'
        },
        {
            image: 'img/gallery/gallery-5.jpg',
            category: 'videos',
            height: 'medium-large-height'
        },
        {
            image: 'img/gallery/gallery-6.jpg',
            category: 'fashion',
            height: 'large-height'
        },
        {
            image: 'img/gallery/gallery-7.jpg',
            category: 'lifestyle',
            height: ''
        },
        {
            image: 'img/gallery/gallery-8.jpg',
            category: 'natural',
            height: 'medium-small-height'
        }
    ];

    // Load More Button Click Handler
    $('.load-more-btn a').on('click', function(e) {
        e.preventDefault();

        var $filter = $('.portfolio-filter');
        var $galleryFilter = $('.gallery-filter');

        if ($filter.length > 0) {
            // Portfolio Load More
            var itemsToAdd = '';
            for (var i = 0; i < 4; i++) {
                var item = morePortfolioItems[Math.floor(Math.random() * morePortfolioItems.length)];
                itemsToAdd += '<div class="pf-item set-bg ' + item.category + '" data-setbg="' + staticPath + item.image + '">' +
                    '<a href="' + staticPath + item.image + '" class="pf-icon image-popup"><span class="icon_plus"></span></a>' +
                    '<div class="pf-text"><h4>' + item.title + '</h4><span>' + item.category + '</span></div></div>';
            }

            $filter.append(itemsToAdd);

            // Re-initialize background images
            $('.set-bg').each(function () {
                var bg = $(this).data('setbg');
                $(this).css('background-image', 'url(' + bg + ')');
            });

            // Re-initialize isotope
            $filter.isotope('appended', $filter.find('.pf-item:last-child').prevAll().slice(0, 4));

            // Re-initialize image popup
            $('.image-popup').magnificPopup({
                type: 'image'
            });

        } else if ($galleryFilter.length > 0) {
            // Gallery Load More
            var itemsToAdd = '';
            for (var i = 0; i < 4; i++) {
                var item = moreGalleryItems[Math.floor(Math.random() * moreGalleryItems.length)];
                var heightClass = item.height ? ' ' + item.height : '';
                itemsToAdd += '<div class="gf-item' + heightClass + ' set-bg ' + item.category + '" data-setbg="' + staticPath + item.image + '">' +
                    '<a href="' + staticPath + item.image + '" class="gf-icon image-popup"><span class="icon_plus"></span></a></div>';
            }

            $galleryFilter.append(itemsToAdd);

            // Re-initialize background images
            $('.set-bg').each(function () {
                var bg = $(this).data('setbg');
                $(this).css('background-image', 'url(' + bg + ')');
            });

            // Re-initialize isotope
            $galleryFilter.isotope('appended', $galleryFilter.find('.gf-item:last-child').prevAll().slice(0, 4));

            // Re-initialize image popup
            $('.image-popup').magnificPopup({
                type: 'image'
            });
        }

        currentPage++;
    });

})(jQuery);