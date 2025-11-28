/**
 * Distinctive Analytics - Dashboard JavaScript
 * Handles dashboard functionality and interactions
 */

(function() {
    'use strict';
    
    // Dashboard initialization
    document.addEventListener('DOMContentLoaded', function() {
        initDashboard();
        initCharts();
        initNotifications();
        initQuickActions();
    });
    
    /**
     * Initialize dashboard components
     */
    function initDashboard() {
        // Add loading animations
        const cards = document.querySelectorAll('.card');
        cards.forEach((card, index) => {
            card.style.animationDelay = `${index * 0.1}s`;
            card.classList.add('fade-in');
        });
        
        // Initialize tooltips
        if (typeof bootstrap !== 'undefined') {
            var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
            var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
                return new bootstrap.Tooltip(tooltipTriggerEl);
            });
        }
    }
    
    /**
     * Initialize dashboard charts
     */
    function initCharts() {
        // Progress charts
        const progressBars = document.querySelectorAll('.progress-bar');
        progressBars.forEach(bar => {
            const width = bar.style.width || bar.getAttribute('data-width') || '0%';
            bar.style.width = '0%';
            setTimeout(() => {
                bar.style.transition = 'width 1s ease-in-out';
                bar.style.width = width;
            }, 500);
        });
        
        // Quiz completion charts
        initQuizCompletionChart();
        initPerformanceChart();
    }
    
    /**
     * Initialize quiz completion chart
     */
    function initQuizCompletionChart() {
        const chartElement = document.getElementById('quizCompletionChart');
        if (!chartElement) return;
        
        // Simple canvas-based chart
        const canvas = document.createElement('canvas');
        canvas.width = 200;
        canvas.height = 200;
        chartElement.appendChild(canvas);
        
        const ctx = canvas.getContext('2d');
        const centerX = canvas.width / 2;
        const centerY = canvas.height / 2;
        const radius = 80;
        
        // Get data from data attributes
        const completed = parseInt(chartElement.dataset.completed || '0');
        const total = parseInt(chartElement.dataset.total || '1');
        const percentage = (completed / total) * 100;
        
        // Draw background circle
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
        ctx.strokeStyle = '#e9ecef';
        ctx.lineWidth = 8;
        ctx.stroke();
        
        // Draw progress arc
        const endAngle = (percentage / 100) * 2 * Math.PI - Math.PI / 2;
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, -Math.PI / 2, endAngle);
        ctx.strokeStyle = '#007bff';
        ctx.lineWidth = 8;
        ctx.lineCap = 'round';
        ctx.stroke();
        
        // Draw percentage text
        ctx.fillStyle = '#333';
        ctx.font = 'bold 24px Arial';
        ctx.textAlign = 'center';
        ctx.textBaseline = 'middle';
        ctx.fillText(`${Math.round(percentage)}%`, centerX, centerY);
    }
    
    /**
     * Initialize performance chart
     */
    function initPerformanceChart() {
        const chartElement = document.getElementById('performanceChart');
        if (!chartElement) return;
        
        // Create a simple bar chart
        const data = JSON.parse(chartElement.dataset.scores || '[]');
        if (data.length === 0) return;
        
        const canvas = document.createElement('canvas');
        canvas.width = 300;
        canvas.height = 150;
        chartElement.appendChild(canvas);
        
        const ctx = canvas.getContext('2d');
        const maxScore = Math.max(...data);
        const barWidth = canvas.width / data.length;
        const maxHeight = canvas.height - 20;
        
        data.forEach((score, index) => {
            const height = (score / maxScore) * maxHeight;
            const x = index * barWidth;
            const y = canvas.height - height;
            
            // Draw bar
            ctx.fillStyle = '#007bff';
            ctx.fillRect(x + 5, y, barWidth - 10, height);
            
            // Draw score text
            ctx.fillStyle = '#333';
            ctx.font = '12px Arial';
            ctx.textAlign = 'center';
            ctx.fillText(score.toString(), x + barWidth / 2, y - 5);
        });
    }
    
    /**
     * Initialize notifications
     */
    function initNotifications() {
        // Auto-hide alerts after 5 seconds
        const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
        alerts.forEach(alert => {
            setTimeout(() => {
                alert.style.opacity = '0';
                alert.style.transform = 'translateY(-20px)';
                setTimeout(() => alert.remove(), 300);
            }, 5000);
        });
        
        // Check for new notifications periodically
        setInterval(checkNotifications, 30000); // Every 30 seconds
    }
    
    /**
     * Check for new notifications
     */
    function checkNotifications() {
        // This would typically make an AJAX call to check for new notifications
        console.log('Checking for new notifications...');
    }
    
    /**
     * Initialize quick actions
     */
    function initQuickActions() {
        const quickActionButtons = document.querySelectorAll('.quick-action');
        quickActionButtons.forEach(button => {
            button.addEventListener('click', function(e) {
                e.preventDefault();
                
                // Add loading state
                const originalText = this.textContent;
                this.innerHTML = '<span class="loading"></span> Loading...';
                this.disabled = true;
                
                // Simulate loading (replace with actual action)
                setTimeout(() => {
                    this.textContent = originalText;
                    this.disabled = false;
                }, 1000);
            });
        });
    }
    
    /**
     * Refresh dashboard data
     */
    function refreshDashboard() {
        const refreshButton = document.querySelector('.refresh-dashboard');
        if (refreshButton) {
            refreshButton.addEventListener('click', function() {
                location.reload();
            });
        }
    }
    
    /**
     * Export dashboard data
     */
    function exportDashboardData() {
        const exportButton = document.querySelector('.export-dashboard');
        if (exportButton) {
            exportButton.addEventListener('click', function() {
                // Implement dashboard data export
                console.log('Exporting dashboard data...');
            });
        }
    }
    
    // Initialize additional features
    refreshDashboard();
    exportDashboardData();
    
    // Add CSS for animations
    const style = document.createElement('style');
    style.textContent = `
        .fade-in {
            opacity: 0;
            animation: fadeInUp 0.6s ease forwards;
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .quick-action:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }
    `;
    document.head.appendChild(style);
    
})();