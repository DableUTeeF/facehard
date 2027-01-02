<script>
import {
  Chart,
  LineController,
  LineElement,
  PointElement,
  LinearScale,
  CategoryScale,
  Title,
  Tooltip,
  Legend
} from 'chart.js';

Chart.register(
    LineController,
    LineElement,
    PointElement,
    LinearScale,
    CategoryScale,
    Title,
    Tooltip,
    Legend
);
const LineChart = {
  props: {
    datasets: {
      type: Array,
    },
    show_ob: Boolean,
    pen_range: Number,
    ta: Number,
    show_ob_fixed_r: Boolean,
    skip_pen_range: Boolean,
  },

  data() {
    return {
      chart: null,
    };
  },

  mounted() {

  },

  beforeUnmount() {
    this.chart?.destroy();
  },
  methods: {
    async setTaAndRedrawChart(ta){
      await this.redrawChart(true);
    },
    async redrawChart(extra_legends=false) {
      this.chart?.destroy();

      this.chart = new Chart(this.$refs.chartCanvas, {
        type: "line",
        data: { datasets: this.datasets },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          animation: false,
          scales: {
            x: {
              type: "linear",
              ticks: { precision: 0, stepSize:  500 },
              title: { display: true, text: "Range (yards)" },
              grid: { color: "#334155" },
            },
            pen: {
              ticks: { precision: 0},
              title: { display: true, text: "Penetration (inches)" },
              grid: { color: "#334155" },
              axis: 'y',
            },
            vs: {
              type: 'linear',
              ticks: { precision: 0, stepSize: this.show_ob ? 5 : 100 },
              title: { display: true, text: this.show_ob ? "Impact Angle" : "Striking Velocity (ft/s)" },
              position: 'right',
              grid: {
                drawOnChartArea: false,
              },
            },
          },
          plugins: {
            horizontalLine: {
              show_ob_fixed_r: this.show_ob_fixed_r,
              ta: this.ta,
              pen_range: this.pen_range,
              skip_pen_range: this.skip_pen_range,
            },
            tooltip: {
              callbacks: {
                label: (context) => {
                  const p = context.raw;
                  if (!extra_legends){
                    return
                  }

                  return [
                    `Range: ${Math.round(p.x).toLocaleString()} yd`,
                    `Penetration: ${p.y.toFixed(2)} in`,
                    `Striking Angle: ${p.ob.toFixed(2)} deg`,
                    `Striking Velocity: ${Math.round(p.vs).toLocaleString()} ft/s`,
                    `Elevation: ${p.elevation.toFixed(2)} deg`,
                  ];
                }
              }
            },
          },
        },
        plugins: [
          {
            id: 'horizontalLine',
            afterDraw(chart, args, options) {
              if (options.show_ob_fixed_r){
                return
              }
              const { ctx, chartArea, scales } = chart;
              const y = scales.pen.getPixelForValue(options.ta);
              ctx.save();
              ctx.beginPath();
              ctx.moveTo(chartArea.left, y);
              ctx.lineTo(chartArea.right, y);
              ctx.strokeStyle = '#FDE047';
              ctx.lineWidth = 1;
              ctx.stroke();
              ctx.restore();
              if (options.skip_pen_range){
                return
              }
              const x = scales.x.getPixelForValue(options.pen_range);
              ctx.save();
              ctx.beginPath();
              ctx.moveTo(x, chartArea.top);
              ctx.lineTo(x, chartArea.bottom);
              ctx.strokeStyle = '#FDE047';
              ctx.lineWidth = 1;
              ctx.stroke();
              ctx.restore();
            }
          }
        ]
      });
    }
  },


};

export default LineChart;

</script>

<template>
  <canvas ref="chartCanvas"></canvas>
</template>

<style scoped>

</style>
